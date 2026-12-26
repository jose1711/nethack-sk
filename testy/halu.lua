-- vymyslené príšery pri halucinácii vo všetkých pádoch
local t = {}
for i = 1, 100 do
  local k = "bogusmon " .. i
  local s = nh.i18n_term("monster", k, 1)
  if s == k then k = "Bogusmon " .. i; s = nh.i18n_term("monster", k, 1) end
  if s ~= k then t[#t+1] = s .. " | " .. nh.i18n_format("You kill %s!", s) .. " | " .. nh.i18n_format("You swap places with %s.", s) .. " | " .. nh.i18n_format("You feel very attracted to %s.", s) .. " | " .. nh.i18n_format("%s gaze confuses you!", s) end
end
nh.text(table.concat(t, "\n"))
