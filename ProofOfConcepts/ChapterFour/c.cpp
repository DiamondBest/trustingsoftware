//codice sorgente in grado di generare prog.exe
//viene rilasciata una versione di prog.exe con gli indirizzi di memoria già verificati manualmente

#include <cstdio>
void stampaTutto();

int main() {
    stampaTutto();
    std::printf("Siamo nel Main.");
    return 0;
}

void stampaTutto(){
        std::printf("Mi hai trovato.");
}
