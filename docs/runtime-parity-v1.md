# Runtime parity v1 – GPT Byggaren 1.7.1

Sex aktiverade distributionsmål: ChatGPT Chat, OpenAI Plugin, Claude Projects, Claude Skills, Claude Plugin och OpenCode. Custom GPT är historiskt och avaktiverat.

Alla mål härleds från samma canonical core och fyra domänskills. De ska ha identiska capability-, artifact-, workspace/state- och verktygskontrakt. Validering före progression och canonical YAML som sanningskälla gäller samtliga.

## Plattformsgränser

Chat och OpenCode kan använda filer och Python när värden stödjer det. Claude Projects använder projektinstruktioner och filutbyte. Claude Skills, Claude Plugin och OpenAI Plugin använder skills och paketerade resurser; för full exekvering krävs hostens Python och persistenta arbetsyta samt separat domänmotor vid behov. Claude Plugin tillhandahåller även start-router. Praktisk aktivering, filhantering och Sparx EA-import måste verifieras separat.

## Automatiska gates

Kanonical byggmotor och validator kontrollerar alla sex paket. scripts/test_six_runtime_contracts.py jämför de sex kontrakten och Claude start-router; scripts/test_runtime_archive_parity.py bevarar tidigare specialkontroller; MMP-arkiv- och exekveringstester kontrollerar domänresurserna. Den äldre validate_runtime_parity.py tillhör historisk Custom GPT-byggkedja och körs inte i aktuell CI/release.

Strukturell paritet innebär inte verifierad funktionell värdmiljöparitet.
