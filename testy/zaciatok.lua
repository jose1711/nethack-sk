des.level_init({ style = "solidfill", fg = " " });
des.level_flags("mazelevel", "noflip");
des.map([[
|---------|--------|
|.........|........|
|.........+........|
|.........|........|
|---------|--------|
]]);
des.region({ region={11,1,18,3}, type="shop", lit=1, filled=1 });
des.region({ region={1,1,9,3}, lit=1 });
des.teleport_region({ region = {1,2,1,2}, region_islev=0 });
des.door("open",10,2);
des.feature("fountain",1,1);
des.feature("sink",2,1);
des.altar({ coord={3,1}, align="neutral", type="altar" });
