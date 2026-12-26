des.level_init({ style = "solidfill", fg = " " });
des.level_flags("mazelevel", "noflip");
des.map([[
|---------|
|T..+.+...|
|---------|
]]);
des.teleport_region({ region = {3,1,3,1}, region_islev=0 });
des.door("locked",4,1);
des.door("locked",6,1);
des.object("axe",{3,1});
des.object("skeleton key",{3,1});
