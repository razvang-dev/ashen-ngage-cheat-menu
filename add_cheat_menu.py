#!/usr/bin/env python3
"""
Ashen (Nokia N-Gage, retail 1.06) - Cheat menu
by RazvanG - https://github.com/razvang-dev

Adds Cheats to the main menu and to the pause menu, with ten switches.
Three of them, and the FPS counter, cannot be turned on in the retail game.
Needs Python 3.8 or newer and your own dump of the game. Nothing else to install.

  python add_cheat_menu.py DUMP [-o OUTPUT.zip]

DUMP is a .zip or a folder. It is only read, never changed.
"""
import argparse,hashlib,os,struct,sys,zipfile

APP='system/apps/6r21/6r21.app'
ORIGINAL='e4faf7c1e2304e1d5c64ed8249576bf1957e4d2fb87e6182d1613e26fbde4d6c'
RESULT='ffdc2a73e11027c5aad3c9badba50bbc623b980099afc0da0646b3f5a39134c0'
BASE=0x10000000;CODE=0x7c
PATCHES=[  # address, original instruction, new instruction
    (0x10019390, 0xe59f2018, 0xea036619),  # main menu: add Cheats
    (0x100196f4, 0xe3a03028, 0xe3a03020),  # Cheat Menu: start higher, for one more line
    (0x100197b0, 0xe3a03089, 0xe3a03c02),  # God mode: key 5 no longer changes it unseen
    (0x1001985c, 0xe3a0308a, 0xe3a03c02),  # Infinite Ammo: same
    (0x100198c4, 0xe59f2028, 0xea0364d3),  # Cheat Menu: add More Cheats
    (0x1001c320, 0xe59f200c, 0xea035a46),  # pause menu: add Cheats
    (0x10021a10, 0x10022b3c, 0x100f2ce0),  # screen 0x3b, not used by the game: the new page
    (0x10022fe4, 0xe2462006, 0xea033f98),  # menu events: also handle the new ones
]
NEW=bytes.fromhex('''
030c8fe23a0080e2211ea0e3140000ebfc329fe503208fe0de99fcea0870a0e10980a0e1030c8fe2240080e2221ea0e30b00
00eb0780a0e1d8329fe503208fe0219bfcea0a80a0e1020c8fe2f20080e2221ea0e3020000ebc0329fe503208fe0b0a5fcea
70402de90050a0e10160a0e1714f87e2034a84e2002094e5033a62e2ac0053e31500003a030a44e2020080e03a3ffeeb0030
94e58c3083e2003084e50040a0e10410a0e10800a0e11f20a0e33830a0e37f28ffeb0500a0e14a0000eb640084e50400a0e1
0610a0e10020a0e30940feeb0700a0e10410a0e14a0bfeeb7080bde82830a0e3783087e50130a0e36c3087e50080a0e3715f
87e2035a85e2002095e5030a45e2020080e0bd42feeb003095e5dc3083e2003085e50050a0e10600a0e10510a0e12b20a0e3
023ca0e31928ffeb0600a0e10510a0e13d20a0e33e30a0e34628ffeb011c8fe2de1081e2881081e0b010d1e1020c8fe20800
80e2010080e0200000eb640085e50500a0e1021c88e20020a0e3dc3ffeeb0500a0e1021c88e20020a0e3d53ffeeb0400a0e1
0810a0e1220000eb0010d0e58c2085e24810c2e50700a0e10510a0e1160bfeeb018088e20a0058e3ceffff3a58319fe50320
8fe00600a0e10710a0e17796fceb0700a0e10010a0e3b196fceb0700a0e10010a0e3ec96fceb72bffcea713f87e2033a83e2
002093e5201082e2001083e5033a43e2023083e02020a0e3022052e2b21090e1b21083e1fbffff1a0300a0e11eff2fe10900
51e3290a80025f0080021eff2f015e0b80e2360e80e200208fe2e02082e20120d2e7020080e01eff2fe1020c56e32c00003a
210e56e32100000a220e56e32400000a023c46e20a0053e32500002a0500a0e1021c46e2e8ffffeb0010d0e5011021e20010
c0e5023c46e2090053e31200000a5e4b85e2364e84e20400a0e1a854fdeb687094e5000057e30b00000a0400a0e14055fdeb
ff0000e2c40087e50400a0e12955fdebff0000e2c80087e5023c46e2020053e30400a001a655fd0b00c6fcea5e0b85e2360e
80e29554fdeb2310a0e3000000ea3b10a0e30800a0e12f0cfeebf7c5fcea062046e235c0fcea9c1ffdff841efdff001dfdff
e41ffdff98999c9a9b9d9e9fa0ff000012002e00460064007e009000a400b800ce0043006800650061007400730000004d00
6f00720065002000430068006500610074007300000047006f00640020004d006f0064006500000049006e00660069006e00
690074006500200041006d006d006f00000041006c006c00200057006500610070006f006e007300000049006e0066006900
6e00690074006500200043006c006900700073000000470068006f0073007400200056006900730069006f006e0000004100
750074006f002000410069006d00000049006e00760069007300690062006c0065000000350078002000440061006d006100
67006500000045006e0065006d007900200052007500730068000000530068006f0077002000460050005300000000000000
00000000000000000000000000000000000000000000000000000000
''')

def patch(data):
    digest=hashlib.sha256(data).hexdigest()
    if digest==RESULT:sys.exit('This copy already has the cheat menu.')
    if digest!=ORIGINAL:sys.exit('6r21.app is not the one from retail 1.06, or it is modified.')
    d=bytearray(data)
    for a,old,new in PATCHES:
        if struct.unpack_from('<I',d,CODE+a-BASE)[0]!=old:sys.exit(f'Unexpected code at {a:#x}')
        struct.pack_into('<I',d,CODE+a-BASE,new)
    size,=struct.unpack_from('<I',d,0x30)
    d[CODE+size:CODE+size]=NEW                  # new code after the old
    for o in (0x30,0x6c,0x70):                  # code size, start of the imports, start of the relocations
        struct.pack_into('<I',d,o,struct.unpack_from('<I',d,o)[0]+len(NEW))
    size+=len(NEW)                              # checksum of the code
    struct.pack_into('<I',d,0x18,sum(struct.unpack_from(f'<{size//4}I',d,CODE))&0xffffffff)
    if hashlib.sha256(d).hexdigest()!=RESULT:sys.exit('Unexpected result.')
    return bytes(d)

def dump_files(src):
    if os.path.isdir(src):
        for folder,_,names in os.walk(src):
            for n in sorted(names):
                p=os.path.join(folder,n)
                with open(p,'rb') as f:yield os.path.relpath(p,src).replace(os.sep,'/'),f.read()
    else:
        with zipfile.ZipFile(src) as z:
            for i in z.infolist():
                if not i.is_dir():yield i.filename,z.read(i)

def main():
    ap=argparse.ArgumentParser(description='Cheat menu for Ashen on N-Gage.')
    ap.add_argument('dump');ap.add_argument('-o','--output');a=ap.parse_args()
    src=os.path.normpath(a.dump)
    if not os.path.isdir(src) and not zipfile.is_zipfile(src):sys.exit('The dump must be a .zip or a folder.')
    out=a.output or (src[:-4] if src.lower().endswith('.zip') else src)+' (Cheat Menu).zip'
    if os.path.abspath(out)==os.path.abspath(src):sys.exit('The output cannot be the dump itself.')
    files=list(dump_files(src));hits=[n for n,_ in files if ('/'+n.lower()).endswith('/'+APP)]
    if len(hits)!=1:sys.exit('There must be exactly one '+APP+' in the dump.')
    files=[(n,patch(d) if n==hits[0] else d) for n,d in files]
    part=out+'.part'
    try:
        with zipfile.ZipFile(part,'w',zipfile.ZIP_DEFLATED) as z:
            for n,d in files:z.writestr(n,d)
        os.replace(part,out)
    except BaseException:
        if os.path.exists(part):os.remove(part)
        raise
    print('Done:',out)

if __name__=='__main__':main()

# Source of the new code (ARM), placed at 0x100f2bfc. It needs no relocations.
#
# main_menu:
#  adrl r0, t_cheats
#  mov r1, #0x210
#  bl button                      @ new line, opens a page
#  ldr r3, k_main
# o_main:
#  add r2, pc, r3
#  b #0x10019394
# cheat_menu:
#  mov r7, r8
#  mov r8, sb
#  adrl r0, t_more
#  mov r1, #0x220
#  bl button                      @ new line, opens a page
#  mov r8, r7
#  ldr r3, k_cheat
# o_cheat:
#  add r2, pc, r3
#  b #0x100198c8
# pause_menu:
#  mov r8, sl
#  adrl r0, t_cheats
#  mov r1, #0x220
#  bl button                      @ new line, opens a page
#  ldr r3, k_pause
# o_pause:
#  add r2, pc, r3
#  b #0x1001c324
# button:
#  push {r4, r5, r6, lr}
#  mov r5, r0
#  mov r6, r1
#  add r4, r7, #0x1c4
#  add r4, r4, #0x3000
#  ldr r2, [r4]
#  rsb r3, r2, #0x3000
#  cmp r3, #0xac
#  blo b_end
#  sub r0, r4, #0x3000
#  add r0, r0, r2
#  bl #0x1008297c                 @ the game's own menu line
#  ldr r3, [r4]
#  add r3, r3, #0x8c
#  str r3, [r4]
#  mov r4, r0
#  mov r1, r4
#  mov r0, r8
#  mov r2, #0x1f
#  mov r3, #0x38
#  bl #0x100bceb4
#  mov r0, r5
#  bl copy                        @ the game writes to its texts
#  str r0, [r4, #0x64]
#  mov r0, r4
#  mov r1, r6
#  mov r2, #0
#  bl #0x10082cf8
#  mov r0, r7
#  mov r1, r4
#  bl #0x10075a08
# b_end:
#  pop {r4, r5, r6, pc}
# more_page:
#  mov r3, #0x28
#  str r3, [r7, #0x78]
#  mov r3, #1
#  str r3, [r7, #0x6c]
#  mov r8, #0
# m_next:
#  add r5, r7, #0x1c4
#  add r5, r5, #0x3000
#  ldr r2, [r5]
#  sub r0, r5, #0x3000
#  add r0, r0, r2
#  bl #0x10083804                 @ the game's own yes / no line
#  ldr r3, [r5]
#  add r3, r3, #0xdc
#  str r3, [r5]
#  mov r5, r0
#  mov r0, r6
#  mov r1, r5
#  mov r2, #0x2b
#  mov r3, #0x200
#  bl #0x100bcd98
#  mov r0, r6
#  mov r1, r5
#  mov r2, #0x3d
#  mov r3, #0x3e
#  bl #0x100bce60
#  adrl r1, offsets
#  add r1, r1, r8, lsl #1
#  ldrh r1, [r1]
#  adrl r0, texts
#  add r0, r0, r1
#  bl copy                        @ the game writes to its texts
#  str r0, [r5, #0x64]
#  mov r0, r5
#  add r1, r8, #0x200
#  mov r2, #0
#  bl #0x10082cec
#  mov r0, r5
#  add r1, r8, #0x200
#  mov r2, #0
#  bl #0x10082ce0
#  mov r0, r4
#  mov r1, r8
#  bl switch
#  ldrb r1, [r0]
#  add r2, r5, #0x8c
#  strb r1, [r2, #0x48]
#  mov r0, r7
#  mov r1, r5
#  bl #0x10075a08
#  add r8, r8, #1
#  cmp r8, #10
#  blo m_next
#  ldr r3, k_more
# o_more:
#  add r2, pc, r3
#  mov r0, r6
#  mov r1, r7
#  bl #0x100187ac
#  mov r0, r7
#  mov r1, #0
#  bl #0x100188a0
#  mov r0, r7
#  mov r1, #0
#  bl #0x10018998
#  b #0x10022bb4
# copy:
#  add r3, r7, #0x1c4
#  add r3, r3, #0x3000
#  ldr r2, [r3]
#  add r1, r2, #0x20
#  str r1, [r3]
#  sub r3, r3, #0x3000
#  add r3, r3, r2
#  mov r2, #0x20
# c_next:
#  subs r2, r2, #2
#  ldrh r1, [r0, r2]
#  strh r1, [r3, r2]
#  bne c_next
#  mov r0, r3
#  bx lr
# switch:
#  cmp r1, #9
#  addeq r0, r0, #0x29000
#  addeq r0, r0, #0x5f
#  bxeq lr
#  add r0, r0, #0x17800
#  add r0, r0, #0x360
#  adrl r2, list
#  ldrb r2, [r2, r1]
#  add r0, r0, r2
#  bx lr
# event:
#  cmp r6, #0x200
#  blo e_game
#  cmp r6, #0x210
#  beq e_cheats
#  cmp r6, #0x220
#  beq e_more
#  sub r3, r6, #0x200
#  cmp r3, #10
#  bhs e_game
#  mov r0, r5
#  sub r1, r6, #0x200
#  bl switch
#  ldrb r1, [r0]
#  eor r1, r1, #1
#  strb r1, [r0]
#  sub r3, r6, #0x200
#  cmp r3, #9
#  beq e_done
#  add r4, r5, #0x17800
#  add r4, r4, #0x360
#  mov r0, r4
#  bl #0x10048148                 @ mark: cheats were used
#  ldr r7, [r4, #0x68]            @ the player, 0 outside a level
#  cmp r7, #0
#  beq e_done
#  mov r0, r4
#  bl #0x100483bc                 @ God Mode
#  and r0, r0, #0xff
#  str r0, [r7, #0xc4]
#  mov r0, r4
#  bl #0x10048370                 @ Infinite Ammo
#  and r0, r0, #0xff
#  str r0, [r7, #0xc8]
#  sub r3, r6, #0x200
#  cmp r3, #2
#  moveq r0, r4
#  bleq #0x1004857c               @ give all weapons now
# e_done:
#  b #0x100246e8
# e_cheats:
#  add r0, r5, #0x17800
#  add r0, r0, #0x360
#  bl #0x10048148                 @ mark: cheats were used
#  mov r1, #0x23
#  b e_open
# e_more:
#  mov r1, #0x3b
# e_open:
#  mov r0, r8
#  bl #0x10075fc4                 @ open a page
#  b #0x100246e8
# e_game:
#  sub r2, r6, #6
#  b #0x10022fe8
# k_main: .word 0x100c4bb4 - o_main - 8
# k_cheat: .word 0x100c4ac4 - o_cheat - 8
# k_more: .word 0x100c4ac4 - o_more - 8
# k_pause: .word 0x100c4c44 - o_pause - 8
# list: .byte 0x98, 0x99, 0x9c, 0x9a, 0x9b, 0x9d, 0x9e, 0x9f, 0xa0, 0xff
# offsets: .hword 0, 18, 46, 70, 100, 126, 144, 164, 184, 206
# t_cheats: "Cheats"      @ all texts are UTF-16 and end with 0
# t_more: "More Cheats"
# texts: "God Mode", "Infinite Ammo", "All Weapons", "Infinite Clips", "Ghost Vision", "Auto Aim", "Invisible", "5x Damage", "Enemy Rush", "Show FPS"
