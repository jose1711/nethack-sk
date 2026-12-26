local t, zle = {}, 0
local P = [[killed by a newt
killed by a kitten called Mourek
killed by the Wizard of Yendor
killed by Medusa
killed by an invisible soldier ant
killed by a hallucinogen-distorted jackal
killed by Mr. Asidonhopo; the shopkeeper
killed by Ms. Izchak; the shopkeeper, while praying
killed by a jackal, while sleeping
killed by an arrow
killed by a dagger
killed by daggers
killed by a boulder
killed by a potion of acid
killed by a scroll of fire
killed by a wand
killed by an exploding wand
killed by an exploding chest
killed by a falling rock
killed by a gas spore's explosion
killed by a land mine
killed by a magic missile zapped by a kobold shaman
killed by a bolt of fire exhaled by a red dragon
killed by a bolt of cold zapped by himself
killed by the touch of death inflicted by the Arch Priest
killed by strength loss inflicted by a golden naga
killed by the wrath of Odin
killed by Moloch's indifference
killed by handling a silver ring
killed by touching Excalibur
killed by touching The Orb of Fate
killed by kicking a wall
killed by kicking a boulder
killed by kicking an altar
killed by a psychic blast
killed by a system shock
killed by an electric shock
killed by a vampire in bat form
killed by a chameleon imitating a red dragon
killed by a giant mimic disguised as a shopkeeper
killed by a ghost of Dudley
killed by the ghost of Dudley
killed by a cloud of poison gas
killed by colliding with the ceiling
killed by his own pick-axe
killed by her own dwarvish mattock
killed by terminal frailty
killed by brainlessness
killed by reverting to unhealthy human form
killed by a contusion from a small passage, while fumbling
killed by trying to help a newt out of a pit
killed by Vlad the Impaler
killed by the Oracle
killed by Croesus, while reading a book
killed by a riding accident
killed by an acidic corpse
poisoned by a rotted lichen corpse
poisoned by a killer bee
poisoned by a little dart
poisoned by contaminated water
poisoned by a poisonous corpse
petrified by a cockatrice
petrified by a cockatrice corpse
petrified by touching a cockatrice corpse bare-handed
petrified by throwing a cockatrice corpse bare-handed
petrified by kicking a chickatrice corpse barefoot
petrified by wielding a cockatrice corpse bare-handed
petrified by losing gloves while wielding a cockatrice corpse
petrified by tasting cockatrice meat
petrified by a cockatrice egg
petrified by swallowing a cockatrice whole
petrified by Medusa's gaze
petrified by deliberately meeting Medusa's gaze
turned to slime by a green slime
turned into green slime
drowned in a moat by a giant eel
drowned in a pool of water by an electric eel
drowned in deep water
burned by molten lava
burned by burning
dissolved in molten lava
crushed to death by a falling drawbridge
crushed to death by a boulder
choked on a food ration
choked on an apple
choked on a quick snack
choked on a lichen corpse
died of starvation
died of starvation, while fainted
unwisely ate the brain of Death
unwisely ate the body of Pestilence
fell onto a sink
fell into a chasm
quit
killed by died
killed himself by breaking a wand
zapped herself with a spell
zapped himself with a wand of lightning
slipped while mounting a saddled pony
committed suicide
teleported out of the dungeon and fell to his death
killed by a bugbear, while paralyzed by a monster
killed by a bugbear, while frozen by a potion
killed by a bugbear, while helpless
killed by an elven dagger
killed by an elven arrow
killed by a crossbow bolt
killed by a shuriken
killed by an iron chain
killed by a hill orc of Mordor
killed by a priestess of Loki
killed by the high priest of Odin
killed by a guardian Angel of Tyr
killed by a watchman
killed by a human zombie, while vomiting
killed by a death ray
killed by a tower of flame
killed by a fireball
killed by a poisoned blast
killed by an alchemic blast]]
local i = 0
for l in P:gmatch("[^\n]+") do i = i + 1; local s = nh.death_test(l, i % 2 == 0); if not s then zle = zle + 1; s = "??? " .. l end; t[#t+1] = s end
t[#t+1] = "nepreložené: " .. zle
nh.text(table.concat(t, "\n"))
