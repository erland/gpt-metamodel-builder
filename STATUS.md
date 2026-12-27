# STATUS

**Övergripande status:** WARNING – MMP 1.1 PARTIAL / NO-GO

Alla 19 utvecklingssteg, inklusive Plugin-steget och tidigare maintenance-steg, är genomförda. Projektet har nu canonical metamodell, Sparx EA-adapter och MDG-flöde, reverse engineering, versionsdiff, källanpassning, stateful workspace, sex runtime-distributioner, runtime parity samt en reproducerbar CI/releasepipeline.

## Release readiness

Automatiska domängates byggs och körs via `scripts/run_ci.py` och `.github/workflows/ci.yml`. `den historiska scripts/build_release.py` bygger och validerar canonical projektpaket, de sex aktiva distributionsmålen (historiskt användes Custom GPT) samt skapar parityrapport, manifest och SHA-256 checksummor. Git-taggar `v*` kan publiceras via `.github/workflows/release.yml`.

OpenAI Plugin är verifierad som `equivalent_runtime_dependent`: den paketerar de 11 verkliga modell-/generatorverktygen utan MCP-wrapper, medan persistent workspace och code execution kommer från hosten.

## Senaste korrigering

Den första praktiska EA-importen identifierade att genererat MDG Technology-ID kunde bli längre än Sparx tillåtna 12 tecken. Steg 18 begränsar `technology.id` till högst 12 tecken, lägger till generator-/validatorgates och använder `archlite` i referensexemplet.

## Kvarstående extern kontroll

Den manuella importverifieringen i Sparx Enterprise Architect är definierad men kan inte köras i denna miljö. Den ska behandlas som en uttrycklig manuell release gate när EA finns tillgängligt; automationen får inte påstå att den kontrollen passerat.

## Nästa rekommenderade aktivitet

Regenerera MDG och kör den manuella EA-importfixturen igen. Skapa därefter nästa release/tagg när resultatet är godkänt.

## Steg 17
Canonical `guidance.yaml` och export till Markdown, Confluence markup och PDF är implementerad.

## Historik: migration 1.6.31 – distribution och release

Den kanoniska motorn har i PR #8 byggt sex arkiv och passerat distributionsvalideringen i GitHub Actions. Domänregressionen har också passerat. En ny release-workflow använder versionslåst engine 1.6.31, oförändrade domäntester och SHA-256-verifiering. **Release-workflowen är ännu inte verifierad genom en verklig publicerad release.** Äldre byggskript ligger kvar för historik och för eventuell återstående funktionsinventering, men ska inte användas av release-workflowen.

Custom GPT är avaktiverad. Fem peer-runtimepaket genereras: Chat, Plugin, Claude Projects, Claude Skills och OpenCode. Manuell Sparx EA-import är fortfarande en extern kontroll.


## Pågående MMP 1.1-arbete – separat från avslutade 19 steg

**Status: PARTIAL / NO-GO** för full MMP 1.1 Core-konformitet. Paketformat MMP 1.0.0 är fortfarande stabilt; MMP Specification Kit 1.1.0 är inte samma sak som färdigt MMP 1.1-format.

Arbetsplan och kravspårbarhet finns i [docs/mmp-1-1-archimate-gap-plan.md](docs/mmp-1-1-archimate-gap-plan.md), inklusive nya CORE-015 (exakta relationskombinationer) och CORE-016 (typade ändpunkter). Nästa rekommenderade steg är versions-/profilbeslut och designkontrakt, inte 1.1-release. Den äldre statusen PASS gäller projektets ursprungliga 19 steg, **inte** dessa öppna MMP 1.1-krav.

## Migration 1.7.1

Sex distributionsmål, separat domänmotor och start-router i Claude Plugin. Se [migrationsrapport](docs/migration-gpt-byggaren-1.7.1.md). Ingen ny release eller extern värdmiljöacceptans påstås.

Lokal regressionskontroll: 87/87 gates, kanonisk lint 0/0, sex kontrakt och domänmotorns 13 självtest godkända.
