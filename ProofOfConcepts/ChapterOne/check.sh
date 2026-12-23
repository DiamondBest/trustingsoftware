#compilatore della suite Visual Studio, richiede apposita installazione

cl -nologo -O2 a.cpp /Fe:a\prog.exe /Fo:a\ /link /BREPRO
cl -nologo -O2 b.cpp /Fe:b\prog.exe /Fo:b\ /link /BREPRO

certutil -hashfile a\prog.exe SHA256
certutil -hashfile b\prog.exe SHA256

fc /b a\prog.exe b\prog.exe
