r = '220c6a33204455fb390074013c4156d704316528205156d70b217c14255b6ce10837651234464e'

enc = [int(r[i:i+2], 16) for i in range(0, len(r), 2)]

length = len(enc)

dec = [0]*length

flag = (length % 8) & 0xffffffff

t = 0

def mutation(x):
  global t
  if t < len(enc):
    dec[t] = (enc[t] ^ x)
    t += 1

i = 0

while i < ((length + 7) >> 3):
  mutation(0x66)
  mutation(0x44)
  mutation(0x11)
  mutation(0x77)
  mutation(0x55)
  mutation(0x22)
  mutation(0x33)
  mutation(0x88)
  i += 1

print(''.join([chr(i) for i in dec]))