#build con Microsoft (R) C/C++ Optimizing Compiler Version 19.52.37032 for x86 e Windows 11 SDK 10.0.26100.9457

cl /nologo /O2 /EHsc /experimental:deterministic /d1trimfile:"%CD%\\" c.cpp /Fe:prog.exe /link /Brepro /PDBALTPATH:%_PDB% /DYNAMICBASE:NO /FIXED
