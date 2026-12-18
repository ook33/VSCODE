



s = 2

s = s ^ (s << 13);
s = s ^ (s >> 7);
s = s ^ (s << 17);

print(s)