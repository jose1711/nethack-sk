des.level_init({ style = "solidfill", fg = " " });
des.level_flags("mazelevel", "noflip");
des.map([[
|---------------|
|...............|
|..|---------|..|
|..|.........|..|
|..|.........+..|
|..|.........|..|
|..|---------|..|
|...............|
|---------------|
]]);
des.teleport_region({ region = {8,4,8,4} });
des.region({ region={4,3,12,5}, lit=1, type="shop", filled=1, irregular=0 });
des.region(selection.area(1,1,2,7),"lit");
des.door("closed",13,4);
des.object("expensive camera",{8,4});
