cl -nologo -O2 c.cpp /Fe:c\prog.exe /Fo:a\ /BREPRO

#importante
editbin /DYNAMICBASE:NO c\prog.exe
