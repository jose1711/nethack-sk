-- miesto pre testy/ovladanie.py: dvere, truhlica, fontána, schody, pasca, obchodníčka, príšery
des.level_init({ style = "solidfill", fg = " " });
des.level_flags("mazelevel", "noflip");
des.map([[
|-----------------|
|......+..........|
|...............{.|
|.................|
|-----------------|
]]);
des.teleport_region({ region = {6,1,6,1}, region_islev=0 });
des.region({ region = {0,0,18,4}, lit = 1, type = "ordinary" });
des.door("closed",7,1);
des.object("skeleton key",{6,1});
des.object({ id = "chest", x=6, y=1 });
des.stair("down",{1,3});
des.trap({ type = "bear", x=5, y=2, seen=1 });
des.monster({ id = "gnome", x=5, y=1, peaceful=1, asleep=1 });
des.monster({ id = "sewer rat", x=7, y=2, peaceful=0, asleep=1 });
