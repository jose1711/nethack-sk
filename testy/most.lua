des.level_init({ style = "solidfill", fg = " " });
des.level_flags("mazelevel", "noflip");
des.map([[
|---------}|--------|
|---------}|........|
|.........}|........|
|---------}|........|
|---------}|--------|
]]);
des.region({ region={1,2,9,2}, lit=1 });
des.region({ region={12,1,19,3}, lit=1 });
des.teleport_region({ region = {9,2,9,2}, region_islev=0 });
des.drawbridge({ dir="east", state="closed", x=10,y=2});
des.stair("up", 1,2);
