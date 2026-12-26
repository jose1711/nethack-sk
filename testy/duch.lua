local t={}
for _,n in ipairs{"ghost","newt","human zombie"} do local m=nh.monnames(n,{name="Bob",peaceful=true}); t[#t+1]=n..": "..m.Adjmonnam.." / "..m.mon_nam end
nh.text(table.concat(t,"\n"))
