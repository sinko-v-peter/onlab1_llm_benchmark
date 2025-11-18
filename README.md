# Önálló labor 1 – Nyelvi modellek összehasonlítása

Ez a repository egy nyelvi modell benchmark keretrendszert tartalmaz, ahol különböző **kis (SLM)** és **nagy (LLM)** modellek teljesítményét hasonlítom össze.  
A cél, hogy mérhetően összevessem a modelleket szövegértési, kódgenerálási és egyszerű érvelési feladatokon, és megvizsgáljam a minőség–erőforrás–futási idő közötti kompromisszumokat.  
A kis modellek **lokálisan, Docker + Ollama** segítségével futnak a laptopomon, míg a nagyobb modellek részben **felhős API-kon**, részben később egy **erős GPU-s gépen** kerülnek tesztelésre.  
A projekt eredménye egy összehasonlító elemzés lesz, ami gyakorlati iránymutatást ad, hogy adott feladattípushoz mikor elég egy kis modell, és mikor érdemes nagyobb modellt választani.
