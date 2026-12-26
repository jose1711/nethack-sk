local t = {}
local function f(fmt, ...) t[#t+1] = "  " .. nh.i18n_format(fmt, ...) end
local list = {"jackal","kitten","soldier ant","floating eye","human zombie","Medusa","giant rat","baby crocodile","goblin king","Woodland-elf","shopkeeper","yellow light"}
for _,m in ipairs(list) do
  local ok, s = pcall(nh.i18n_term, "monster", m, 1)
  if not ok then t[#t+1] = m .. ": " .. tostring(s) else
  t[#t+1] = "== " .. m .. " / " .. s
  f("You kill %s!", s); f("%s bites!", s); f("%s gaze confuses you!", s)
  f("You feel very attracted to %s.", s); f("You swap places with %s.", s); f("You brush against %s.", s); f("%s is not affected.", s) end
end
nh.text(table.concat(t, "\n"))
