"""Runner launch boundary checks; a fake engine never accesses player data."""
from pathlib import Path
import contextlib,io,os,sys,tempfile,unittest
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import run_tests as runner


class EngineDiscovery(unittest.TestCase):
    def test_invalid_override_never_falls_through(self):
        with patch.dict(os.environ, {"BRINE_GODOT": sys.executable}):
            self.assertIsNone(runner.resolve_engine("missing-brine-executable-123"))

    def test_explicit_then_environment_then_path(self):
        for flag, env, candidates in [
            ("cli path", "configured", ["cli path"]),
            (None, "configured", ["configured"]),
            (None, "", ["godot", "godot4"]),
        ]:
            with self.subTest(candidates=candidates), patch.dict(os.environ, {"BRINE_GODOT": env}):
                with patch("shutil.which", side_effect=lambda name: "/found" if name == candidates[-1] else None) as lookup:
                    self.assertEqual(runner.resolve_engine(flag), "/found")
                    self.assertEqual([call.args[0] for call in lookup.call_args_list], candidates)

    def test_discovery_works_without_engine_and_missing_engine_does_not_launch(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "tests").mkdir()
            (root / "tests/test_probe.gd").write_text("extends SceneTree\n")
            with patch.object(runner, "ROOT", root), patch.object(runner, "run_process") as launch, \
                    patch("shutil.which", return_value=None), contextlib.redirect_stdout(io.StringIO()), \
                    contextlib.redirect_stderr(io.StringIO()) as errors:
                self.assertEqual(runner.run(["--list", "--only", "test_probe"]), 0)
                self.assertEqual(runner.run(["--only", "test_probe"]), 2)
                self.assertIn("--godot", errors.getvalue())
                self.assertFalse((root / "output").exists())
                launch.assert_not_called()

class Isolation(unittest.TestCase):
    def fixture(self,folder):
        root=Path(folder);(root/'tests').mkdir();(root/'tests/test_probe.gd').write_text('extends SceneTree\n')
        return root
    def run_fake(self,root,seen):
        def fake(cmd,log,timeout,**kwargs):
            seen.append(kwargs['env']);return 0,'PASS',False,False
        with patch.object(runner,'ROOT',root),patch.object(runner,'run_process',fake),contextlib.redirect_stdout(io.StringIO()):
            return runner.run(['--only','test_probe','--godot',sys.executable])
    @unittest.skipUnless(sys.platform=='win32','Windows APPDATA contract')
    def test_default_never_launches_against_real_profile(self):
        with tempfile.TemporaryDirectory() as folder:
            root=self.fixture(folder);seen=[]
            real=Path.home()/'AppData/Roaming'
            with patch.dict(os.environ,{'APPDATA':str(real)}):self.assertEqual(self.run_fake(root,seen),0)
            self.assertEqual(len(seen),1)
            self.assertNotEqual(Path(seen[0]['APPDATA']).resolve(),real.resolve())
            self.assertEqual(seen[0]['BRINESPACE_TEST_USER_DIR'],(Path(seen[0]['APPDATA'])/'Godot/app_userdata/BrineSpace').as_posix())
    @unittest.skipUnless(sys.platform=='win32','Windows APPDATA contract')
    def test_explicit_fixture_cannot_redirect_to_real_profile(self):
        with tempfile.TemporaryDirectory() as folder:
            root=self.fixture(folder);seen=[]
            with patch.object(runner,'own_scratch',return_value=Path.home()/'AppData/Roaming'):
                with self.assertRaises(ValueError):self.run_fake(root,seen)
            self.assertEqual(seen,[])
    def test_darwin_launch_uses_scratch_home(self):
        with tempfile.TemporaryDirectory() as folder:
            root=self.fixture(folder);seen=[]
            with patch.object(sys,'platform','darwin'):self.assertEqual(self.run_fake(root,seen),0)
            chosen=Path(seen[0]['HOME'])
            self.assertNotEqual(chosen,Path.home())
            self.assertEqual(seen[0]['BRINESPACE_TEST_USER_DIR'],(chosen/'Library/Application Support/Godot/app_userdata/BrineSpace').as_posix())
    def test_linux_launch_uses_scratch_xdg(self):
        with tempfile.TemporaryDirectory() as folder:
            root=self.fixture(folder);seen=[]
            with patch.object(sys,'platform','linux'):self.assertEqual(self.run_fake(root,seen),0)
            chosen=Path(seen[0]['XDG_DATA_HOME'])
            self.assertEqual(seen[0]['BRINESPACE_TEST_USER_DIR'],(chosen/'Godot/app_userdata/BrineSpace').as_posix())

if __name__=='__main__':unittest.main()
