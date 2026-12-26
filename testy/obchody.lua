-- typy obchodov a bohovia v rôznych pádoch
local t = {}
for _, s in ipairs({"general store","used armor dealership","second-hand bookstore","liquor emporium","antique weapons outlet","delicatessen","jewelers","quality apparel and accessories","hardware store","rare books","health food store","lighting store"}) do
  t[#t+1] = nh.i18n_format("You enter %s %s!", "Izchak", nh.i18n_term("shop", s, 1))
end
for _, g in ipairs({"Odin","Venus","Blind Io","Huan Ti","Athena"}) do
  local b = nh.i18n_term("god", g, 1)
  for _, f in ipairs({"You feel the power of %s.","You offer the Amulet of Yendor to %s...","You are not able to call upon %s to turn aside evilness."}) do t[#t+1] = nh.i18n_format(f, b) end
  t[#t+1] = nh.i18n_format("You sense a conflict between %s and %s.", b, nh.i18n_term("god", "Loki", 1))
end
nh.text(table.concat(t, "\n"))
