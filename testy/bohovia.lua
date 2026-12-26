-- modlitba ku všetkým bohom
local t = {}
for _, g in ipairs({"Quetzalcoatl","Camaxtli","Huhetotl","Mitra","Crom","Set","Anu","Ishtar","Anshar","Athena","Hermes","Poseidon","Lugh","Brigit","Manannan Mac Lir","Shan Lai Ching","Chih Sung-tzu","Huan Ti","Issek","Mog","Kos","Mercury","Venus","Mars","Amaterasu Omikami","Raijin","Susanowo","Blind Io","The Lady","Offler","Tyr","Odin","Loki","Ptah","Thoth","Anhur","Moloch"}) do
  t[#t+1] = nh.i18n_format("You begin praying to %s.", nh.i18n_term("god", g, 1))
end
nh.text(table.concat(t, "\n"))
