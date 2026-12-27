# PROJECT

## Projektnamn
Metamodel Builder

## Syfte
Skapa och förvalta verktygsneutrala metamodeller med canonical YAML som sanningskälla och med Sparx Enterprise Architect MDG Technology som första fullständiga exportformat.

## Arkitekturbeslut
- Canonical semantik är verktygsneutral.
- Sparx EA är en separat plattformsadapter.
- Projektet är stateful och ska kunna återupptas från projekt-ZIP.
- Genererade artefakter är aldrig canonical source.
- Provenance ska bevaras vid import och härledning från externa standarder.
- ChatGPT Chat, Claude Projects, Claude Skills, Claude Plugin, OpenCode och OpenAI Plugin är aktiva distributionsmål.
- OpenAI Plugin är en aktiv `equivalent_runtime_dependent` peer runtime: samma canonical modell och tool-kontrakt, men full exekveringsparitet kräver persistent writable workspace och kompatibel code execution från hosten.
- Claude Projects och Claude Plugin kräver faktisk värdmiljöverifiering.

## Nuvarande fas
Alla 19 utvecklingssteg är genomförda ur automatiserat projektperspektiv. OpenAI Plugin ingår nu som verifierad runtime-dependent peer distribution. Senaste maintenance-steget korrigerar Sparx MDG Technology-ID till högst 12 tecken efter praktisk importfeedback. Manuell Sparx EA-importverifiering ska köras om som extern gate.

## Historik: migration till GPT Byggaren 1.6.31

Den aktuella distributionsarkitekturen använder gemensam canonical core, fyra modulära Skills och fem runtime-mål: Chat ZIP, OpenAI Plugin, Claude Projects, Claude Skills och OpenCode. Historiskt Custom GPT-stöd ingår inte längre i den aktiva byggkedjan. De elva produktverktygen och den verktygsneutrala YAML-modellen förblir oförändrade. En verklig Sparx EA-import verifieras separat.

## Migration till GPT Byggaren 1.7.1

Sex runtime-mål, oförändrade fyra kanoniska Skills och elva verktyg. Claude Plugin får en genererad start-router. MMP 1.1-arbetet och externa gates är oförändrade.
