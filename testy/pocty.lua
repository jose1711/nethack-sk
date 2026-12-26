-- zhoda slovesa s počtom: 1 šíp, 2 šípy, 5 šípov
local t = {}
for _,n in ipairs({"arrow","2 arrows","5 arrows","dagger","3 daggers","7 daggers"}) do
  local d = obj.new(n):doname(true)
  t[#t+1] = nh.i18n_format("Egads!  %s bite your %s!", d, "noha")
  t[#t+1] = nh.i18n_format("%s fall down the stairs.", d)
end
nh.text(table.concat(t, "\n"))
