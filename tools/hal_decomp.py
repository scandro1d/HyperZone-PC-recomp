#!/usr/bin/env python3
"""HAL Laboratory LZ decompressor as used by HyperZone (routine $00:89E6).
usage: hal_decomp.py ROM BANK:ADDR OUT"""
import sys

def lorom(bank, addr):
    return (bank & 0x7f) * 0x8000 + (addr & 0x7fff)

def decompress(rom, ofs):
    out = bytearray()
    p = ofs
    while True:
        b = rom[p]; p += 1
        if b == 0xff:
            return bytes(out), p - ofs
        if (b & 0xe0) == 0xe0:
            cmd = (b << 3) & 0xe0
            n = (((b & 3) << 8) | rom[p]) + 1; p += 1
        else:
            cmd = b & 0xe0
            n = (b & 0x1f) + 1
        if cmd < 0x80:
            if cmd == 0x20:
                out += bytes([rom[p]]) * n; p += 1
            elif cmd == 0x40:
                out += bytes(rom[p:p + 2]) * n; p += 2
            elif cmd == 0x60:
                v = rom[p]; p += 1
                for i in range(n): out.append((v + i) & 0xff)
            else:
                out += rom[p:p + n]; p += n
        else:
            src = rom[p] << 8 | rom[p + 1]; p += 2
            if cmd == 0xa0:
                for i in range(n): out.append(int('{:08b}'.format(out[src + i])[::-1], 2))
            elif cmd == 0xc0:
                for i in range(n): out.append(out[src - i])
            else:
                for i in range(n): out.append(out[src + i])

if __name__ == '__main__':
    rom = open(sys.argv[1], 'rb').read()
    bank, addr = (int(v, 16) for v in sys.argv[2].split(':'))
    data, used = decompress(rom, lorom(bank, addr))
    open(sys.argv[3], 'wb').write(data)
    print('%d bytes from %d' % (len(data), used))
