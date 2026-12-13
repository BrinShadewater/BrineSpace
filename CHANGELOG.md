# BrineSpace Dev Log

[Play on itch.io](https://brinshadewater.itch.io/brinespace) · [Shadewater Labs](https://shadewaterlabs.com/projects/brinespace#dev-log)

## 5.2 · What the station remembers

**In development · Windows · December 13, 2026**

Every room you build leaves a mark on the expedition recorder, even if you scrap it. Back at the console, spend the Data you brought home, play a recovered tape or see who answers the relay. These changes are in development and aren't in the 0.5.0 download.

### New Loop and the seabed survey

- Preview the seabed before you commit to a dive. Change the seed or rock density and check the survey grid for the core, rock formations and any deposits placed by the map author.
- The expedition manifest shows the starting supplies for your chosen architect. It groups unidentified crew by where to look for them without giving away their names.
- Start from a saved Map Editor layout. The expedition takes its own copy, so you can edit or remove the original map and still use Continue Loop. A fresh expedition adds its own recovery sites and resources.
- Starting over keeps your previous checkpoint until you deliberately save the new expedition. Changing the hallway finish no longer replaces that checkpoint.

### Construction and the station controls

- The hand takes up less of the desktop view. Each blueprint carries its room on a metal-framed wafer with four pockets for costs and effects. The same face follows the room from your hand to the placement preview and the reader.
- A held blueprint shows your current rotation shortcut. Straight corridors, corners and junctions show their painted decks. If a placement is blocked you can still see the floor underneath it.
- Pause sits at the top centre. The cycle panel agrees with the Pause light, and Comms tells you when a conversation is holding the simulation.
- Follow an incident straight to a breach, a drone in danger or a room needing quarantine. Critical alerts appear immediately and survive both a busy Journal and a trip through Continue.
- Diagnostics uses room art and department colours. The resource overlay separates what the station produces from what it consumes. Switching the hand backdrop keeps the top of your station view in place.

### Mining, salvage and visibility

- Choose Mine / Salvage to mark a deposit, break up rock or work a wreck. Select an eligible target again to change the order. Active routes show where the drones are going.
- The survey shows what you can see right now. Light direction and obstructions matter. A wreck on an old survey can be out of sight today.
- Select a bay to see its own drone route. A struck drone returns with its cargo, recharges and waits six simulation seconds before it heads out again.
- The mining inspector no longer stalls on an enclosed target. Drones keep facing the right direction while their artwork loads.

### The expedition recorder and Data

- Watch the recorder print your station in the order you built it. Scrap a room and rebuild it somewhere else and both decisions appear on paper. Older saves print the surviving layout.
- Pause the print, revisit the plan or finish early. Summary, Ledger, Findings and Stats cover the build, cycles survived, crew, discoveries and enemies repelled.
- Research is the resource you produce on the station. Look for the flask. Data is the currency you keep between expeditions. Older saves retain their balances.
- The recorder ejects one cassette with your base score, Research bonus and pattern rewards. Pick it up to bank the displayed total. The tally, paper feed and cassette transport each have a separate sound.
- Collecting the cassette switches off the drive. Reduced Motion shows the transfer immediately. Previously credited pattern rewards stay credited once.

### Memory Vault and the pack counter

- Open the same progression cabinet from the title or the station. Orbit and zoom around 56 upgrades on eight department branches. Filter the network and inspect the connections required for your next installation.
- Installed memories light their connections. The side monitors track branch investment. Check your remaining Data before you buy, or use Refund All to recover your upgrade investment.
- On touch screens a tap between nearby memories opens a list of names and holds the network still. Choose one to read its details. Install is a separate action.
- A department pack contains one unowned room from that department. The silver Random pack draws across all seven. An empty pool closes for sales. Your existing unlocks carry over.
- Replay tears open the same wrapper again for free. Pull Next Card spends the displayed price on a new draw. The receipt names the room you actually got.
- Meeting a crew member or companion opens their recruitment offer. Buy their pack to bring them back on future expeditions. The issued card has a portrait, role and biography.
- Purchases and refunds print the item, the change in Data and the new balance. The printer lamp turns amber while the paper feeds and mint when you can tear it off.

### Codex and the Tape Locker

- Browse Rooms, Synergies, Patterns and Transmissions eight records at a time. Sealed cards give clues. Opening a pattern notification takes you straight to Patterns.
- Enlarge a recovered combination to see the two rooms in a Synergy or the three in a Pattern. Follow the room links and check the effect and stabilization details.
- Recovered recordings have their own labelled cassettes. The Tape Locker shows only the ones you have found. Follow the waveform and timed transcript while the reels turn.
- Pause keeps your place, Stop rewinds and Eject returns the tape to its shelf. Selecting a loaded bay leaves the recording where it was. The current voice readings are temporary.

### M.A.T.R.O.N. and the relay

- An architect can bring a recorder Data Module home from exterior salvage. Recovering ordinary ore won't open the relay. You can save while carrying the module through the airlock.
- Insert a recovered Disc, read the transmission and ask a question. Select a highlighted phrase to prepare a follow-up or look up a term in the Word Index. You can also type your own question.
- Watch the uplink, SEND and RECEIVE lights as a signal leaves and the answer comes back. Scroll through an earlier exchange without losing your place, then use Latest reply to catch up.
- Mounting a Disc leaves its unread marker in place. A completed reply and successful save clear it. Request Directive prints a sealed field order beside the terminal.
- Reduced Motion shortens Disc handling and makes the paper available immediately. A failed recorder save keeps the recovered cargo available for another attempt.

### Five crew in motion

- Major Bill keeps his footing on diagonal walks. His belt stays at his hips when he eats or lifts his reader. Dr. Veld now supports her helmet with both hands as she seats it.
- James Branforth carries a lit reader and clears the hatch in a consistent pose. His face stays visible through the glass when he turns with a load.
- Krusher Dom can wake alongside James and return as your chosen architect in a later loop. His inspection display lights up, his gaze follows the case as he lifts it and his stride carries through the first loaded step.
- Marsh plants both boots to lift or release a case, kneels for repairs and swims at crew height with or without cargo. His loaded walk now has eight distinct poses.
- Returning divers face the inner door while the lock drains. Their boots take alternating steps through the crossing, cutting out a 1.6-second turn on the dry side.
- Crew reserve separate places to work. Idle companions yield in narrow passages. A swimming companion can now tell when someone else is blocking the destination.

### Sound, music and warning signals

- Sounding Line and Pressure Works bring the station rotation to eleven tracks. The game remembers listening order between sessions. Survey work and station activity influence what plays next.
- Audio settings show the current track and quiet intervals. Skip to the next track, preview warnings or set their volume separately. Room ambience follows the camera, including a ventilation loop in Life Support.
- Listen for two breaths when oxygen runs low, a metal impact for hull damage and a falling buzz for low power. The terminal quiets down for urgent warnings. A hull warning can still sound after oxygen recovers.
- A new pattern plays two notes. Stabilizing it resolves the phrase. Ore and salvage orders have different sonar and metal cues.
- Electrical faults crackle when they appear, then leave five to twelve seconds between bursts. Leak drips and electrical sounds vary to avoid immediate repeats.

### Room and Map Editor

- Open the shared editor from the title or with F9. Switch between arranging a room and painting or stamping the seabed. Both documents stay open, with undo, redo, saved maps and PNG export.
- The room preview uses the station's own markings, foundations and walls. Opening the editor during an expedition preserves the checkpoint and pause state.
- Autosave keeps the preview and multi-selection intact. Save Before Close keeps drafts across rooms. If both documents have edits, Save, Discard and Keep Editing work by pointer.
- Discard still wins if autosave comes due during confirmation. Map text entry, early closing and an editor shutdown leak have also been fixed.

### Title screen, guides and controls

- Choose Dev Log on the main screen to read this history offline. Switch versions or search for a room, system or fix.
- The intro prepares the Recovery Console as the film ends. The console lights come on in sequence. Turn the dial for white light on Abyssal Survey, sea glass on Hydrophone or amber on BRINE Core.
- The orange Modesty Mode switch and the Accessibility option share one saved choice. It gives BRINE a navy wetsuit with graphite sleeves and legs.
- Settings now has 23 guide topics and nine illustrations you can enlarge. The guide covers the room hand, recorder, packs, Tape Locker and relay. Desktop and touch prompts reflect the controls in use.
- On a controller, use the D-pad and A or B for menus. Pan with the left stick, aim with the right, select or place with R2 and rotate with X. Menu opens Save Game.
- Y opens the relay keyboard and adds spaces while typing. Long questions scroll with the cursor. These controls were tested with simulated input on Windows. Physical Steam Deck testing is still pending.

### Recovery, performance and visual fixes

- Ending an expedition shows save progress. If a progression write fails, keep the checkpoint and retry. An interrupted cleanup can no longer bring back a finished expedition or pay its Data twice.
- Oversized checkpoints are rejected before they can replace a usable save. Starting over after an older checkpoint resets Bill's animation state so the next loop can save.
- Continue and New Loop keep loading through a temporary interruption in drawing, then wait for you at the transmission reader. Windows can prepare the station while you read.
- In one Windows replay, a blocked swimmer caused a crew update to take 5.8 seconds. The same update took under a millisecond after the fix. This was a specific stall in a cycle 75 save.
- On the test PC, the first switch from the Room Editor to the Map Editor fell from 6.86 to 2.81 seconds. Returning from a 65-room recap to the title fell from 449 to 300 milliseconds.
- Floors, walls and drifting ocean snow stay aligned through a camera reversal. Solar Array shadows end at the hull, the Mining Drone Bay sits centrally and water shows under the salvage bay doors.

## 0.5.0 · The Vessari have found you

**Released · Windows · November 29, 2026**

Something in the water has noticed the station. A scout can follow your drones home, and the end of a raid doesn't always mean the station is clear. This update shipped on Windows. The Mac download stayed on the separate 0.4.0 RC1 preview.

### Scouts, raids and boarding

- Vessari scouts patrol outside the hull and can threaten an exposed extractor. Open the affected bay and choose Recall Threatened Drone to call it in.
- An encounter can escalate from a scout at the perimeter to a hull raid and boarding. Watch the power budget as well as the approaches to the station.
- Powered exterior floodlights can drive attackers off the hull. The response needs a conscious crew member inside the station and 1 Power to spare.
- Use the Inspector to locate boarders and investigate a blackout. Check affected rooms again after the attack ends. A breach can leave an infestation behind.

### Containing an infestation

- Clear crew and boarders from the affected room before you start a purge. Seal it and allow six seconds for the purge to run. It costs 2 Metal.
- Unlocking the room puts the purge on hold. Check the Inspector for the reason before you send anyone back inside.

### Recovery Console and crew

- The Recovery Console brings Continue Loop, New Loop, Codex, Meta Progression and Room Layout Studio together on the title screen.
- Look at the Codex and progression keys for new records and mastery ranks. When there is nothing new they show recovered rooms and available Data.
- The footer displays the version and short build ID. Credits / Build shows the full details to include in a bug report.
- Crew have revised walking, work and reaction animations around the station.

### Upgrading from the preview

- Update the existing Windows install in the itch app or extract the entire ZIP before starting BrineSpace.exe. The signed game runs offline.
- The ZIP is about 1.46 GB. The complete install is about 1.50 GB, roughly 40% smaller than the Windows 0.4.0 RC1 install.
- Choose Continue Loop to resume an RC1 checkpoint. In the upgrade test, a paid Solar Array order, the core, crew, cycle and resource balances all survived loading and saving again.
- Large stations remain a performance focus. In a comparison of the same 65-room station, the earlier RC1 build held steadier frame times.

## 0.4.0 RC1 · Fresh water and a way back

**Preview · Windows · November 6, 2026**

The Windows preview introduced a seawater intake you have to leave exposed, clearer rescue instructions and a new end-of-expedition report. The macOS 0.4.0 RC1 preview followed separately.

### Water and the first eight blueprints

- New loops start with 4 Water. The opening sequence gives you Salvage Drone Bay fifth, Life Support sixth, Desalination seventh and Corridor eighth. Existing saves keep their hands and supplies.
- A Desalination Unit fits one cell and costs 5 Metal. With its pumps on and the intake facing open ocean, it uses 2 Power to make 2 Water each functioning cycle.
- The intake starts on the north side. The other three sides have doors. Rotate the room to move the intake and check the painted arrow, placement preview and Inspector before you build.
- Block the intake and both production and power draw stop. A room built later can close off a previously working intake.
- Sprinklers use 1 Water for five seconds of spray in each burning room. Water details separate that emergency draw from routine demand. Sprinkler status distinguishes an armed system from one actually spraying, short of water or without power.

### Placement, rerolls and cargo

- The preview warns when a legal build has no safe route for the crew. It distinguishes busy workers from blocked access and points out a powered construction drone when one can help. You still decide whether to build.
- Connected doors suggest placement experiments. Rotation hints only appear for a possible match. Undiscovered recipes stay hidden.
- Rerolls favour other available blueprints. The tooltip explains the cost and recharge of the shared pool. Deck copies and normal room costs still count.
- Metal and Data details separate individual mining and salvage loads from recurring production. Each bay lists its delivery. Cargo enters storage on docking and is limited by spare capacity.
- Large placements check every tile for a blocked Current Turbine intake. Scrapping protects the supports of queued rooms and drone construction orders.

### Rescue and crew movement

- The recovery checklist walks you through matching a door, paying 8 Metal for repairs, opening the ward and providing eight powered seconds for restart. It shows the step currently holding up the rescue.
- After a rescue, use the Inspector or Journal to focus the next connected site you have surveyed. Hidden sites stay off the list.
- Josh applies his 25% torch work bonus when he reaches an architect repairing a derelict ward. Continue can restore him in the middle of a fire evacuation.
- Margot can settle beside someone who is sitting or sleeping. She keeps doorways clear and changes plans if they get up.
- Marsh allows for distance, flooding and traffic when reserving charge for the trip back to his dock. Crew check the full path through tight corridor openings.

### Discoveries and the expedition report

- Stabilizing a pattern awards Archived Data and its blueprint discount immediately. The doubled production bonus starts on the next loop. Previews, forecasts and the saved expedition agree about which bonuses are active.
- The new report keeps your earnings and available balance in view while you look through patterns, characters and station statistics. BRINE's closing remarks depend on the outcome.
- Open Upgrades & Unlocks directly from the report. Returning takes you to the same place with your purchases and remaining balance reflected.
- A rising tick accompanies the count, with a short landing tone for smaller figures and a final chime for Archived Data. Reduced Motion and effects volume apply to the sequence.

### Guide, atmosphere and performance

- Open the Tutorial Guide in Settings at the title or during play. Sixteen topics and five diagrams cover forecasts, diving, airlocks, Moonbay, rescues, progression and saves without spelling out hidden combinations.
- Enlarge a diagram and close it to return to the same caption and reading position. The guide respects text size, keyboard focus and the previous pause state.
- The station gained subtle bloom, depth and pixel texture while the interface stayed sharp. Desalination has blue-green machinery, drains, painted service markings and its own illustrated card.
- Fog reuses the visibility mask until something changes. Loading prepares visible room surfaces, and Settings waits to load guide pictures until you open the guide.
- Forecasts share power calculations during a refresh. Placement, scrapping and idle-drone checks do less repeated work. Automatic stall reports are encoded away from the main game thread.

### Continue Loop and other fixes

- A usable checkpoint puts Continue Loop first. If the primary file is unreadable, Continue identifies and opens the backup. Saving the recovered loop repairs the primary while preserving the last good backup.
- If neither copy can be read, the title warns you and offers New Loop. The pause menu restores the existing save cycle and timestamp after a cold start.
- Closing the window before replacing a different expedition offers Save & Quit, Quit Without Saving or Cancel. Failed saves keep the run open for retry. A failed purchase keeps the selected item in view.
- An enabled, fuelled Clone Lab counts towards demand even when the berths are full. Hovering any part of a large room now shows the same status, including a pending restart.
- Paused and exhausted deposits have different labels. Rock clearance checks for mining drones and wreck clearance checks for salvage drones. Docked Marsh can recharge without a false movement warning.
