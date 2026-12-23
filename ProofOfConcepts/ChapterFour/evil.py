import lief, struct

#indirizzi di partenza generati dalla compilazione di c.cpp,
#potrebbero cambiare a seconda della compilazione e del compilatore,
#viene lasciata una versione già compilata con gli indirizzi verificati a mano
#e riutilizzati qui sotto

indirizzo_printf = 0x00401030
indirizzo_main = 0x00401010
indirizzo_salto = 0x0040127d

binary = lief.parse("prog.exe") 
imagebase = binary.optional_header.imagebase # header 0x00400000

attacker = bytearray()

posizione_push_iniziale = len(attacker) # salvo l'indirizzo di printf attuale
attacker += bytes([0x68]) + b"\x00\x00\x00\x00" # PUSH imm32 -> indirizzo stringa helloworld
attacker += bytes([0xB8]) + struct.pack("<I", indirizzo_printf) # MOV EAX, indirizzo_printf
attacker += bytes([0xFF, 0xD0]) # CALL EAX - registro accumulator.
attacker += bytes([0x83, 0xC4, 0x04]) # ADD ESP, 4 - aggiungo un offset di 4 byte nello stack

posizione_main = len(attacker) # prossima call
attacker += bytes([0xE8]) + b"\x00\x00\x00\x00" # CALL rel32 -> indirizzo_main - chiama l'address del main - main esiste già
attacker += bytes([0xC3]) # RET -> ORIGINALE

msg_offset = len(attacker) # qui non posso usare la sua posizione nello stack, mi tocca calcolarla a mano
attacker += b"Hello world\n\0"

intera_sezione = lief.PE.Section(".inj") # scelto io

intera_sezione.content = list(attacker)
intera_sezione.characteristics = (
    lief.PE.Section.CHARACTERISTICS.CNT_CODE
    | lief.PE.Section.CHARACTERISTICS.MEM_EXECUTE
    | lief.PE.Section.CHARACTERISTICS.MEM_READ
) # caratteristiche che descrivono la natura della sezione aggiunta, con l'or logico si ottiene il valore di tutte e tre insieme
new_intera_sezione = binary.add_section(intera_sezione)
#lief ricrea tutto quanto ripartendo dal binary

#ricalcolo il va della nuova sezione
new_intera_sezione_va = imagebase + new_intera_sezione.virtual_address

helloworld_va = new_intera_sezione_va + msg_offset # calcolo l'indirizzo virtuale della stringa helloworld
struct.pack_into("<I", attacker, posizione_push_iniziale + 1, helloworld_va) sostituisce il valore vuoto iniziale con il valore reale di helloworld
#68 00 00 00 00 -> #68 XX XX XX XX

call_main_va = new_intera_sezione_va + posizione_main # calcolo l'indirizzo virtuale del main
struct.pack_into("<i", attacker, posizione_main + 1, indirizzo_main - (call_main_va + 5)) #sostituisce il valore vuoto iniziale con il valore reale del main
# E8 XX XX XX XX -> Displacement = MAIN_VA - (CALL\_VA + 5) -> Destinazione = Indirizzosuccessivo + Displacement
# indirizzosuccessivo è il prossimo indirizzo da chiamare, displacement sono i byte da usare per spostarsi

new_intera_sezione.content = list(attacker)
#ributto tutto all'interno della nuova sezione

# SOSTITUZIONE INTERA DELLA CHAIN ATTUALE
call_site_rva = indirizzo_salto - imagebase
target_intera_sezione = binary.section_from_rva(call_site_rva)
sec_content = bytearray(target_intera_sezione.content) # prendo la sezione originale e la cambio
off_in_intera_sezione = call_site_rva - target_intera_sezione.virtual_address 
# calcolo l'offset di cambiamento a cui andrà riaggiunta la chain originale
call_rel = new_intera_sezione_va - (indirizzo_salto + 5) # 5 byte
sec_content[off_in_intera_sezione:off_in_intera_sezione + 5] = bytes([0xE8]) + struct.pack("<i", call_rel)
target_intera_sezione.content = list(sec_content)

config = lief.PE.Builder.config_t()
builder = lief.PE.Builder(binary, config)
builder.build()
builder.write("progworking.exe")
