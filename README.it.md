<p align="center">
  <img src="assets/hero-it.png" width="880" alt="A tre regole di una skill, scritte tutte con la stessa sicurezza, si chiede 'chi lo dice?'. La prima, 'escludi dopo 15 clic', era sbagliata e diventa '3 diviso la conversione'. La seconda è una scelta tua. La terza non ha dati e viene segnata come ipotesi.">
</p>

<p align="center">
  <img alt="Formato: Agent Skills" src="https://img.shields.io/badge/formato-Agent%20Skills-7a5f1c?labelColor=17191e">
  <img alt="Funziona con Claude Code, Codex, OpenCode" src="https://img.shields.io/badge/funziona%20con-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20OpenCode-7a5f1c?labelColor=17191e">
  <img alt="Licenza: MIT" src="https://img.shields.io/badge/licenza-MIT-7a5f1c?labelColor=17191e">
</p>

# Says Who: controlla ciò che le skill del tuo agente danno per scontato

**"Escludi una parola chiave dopo 15 clic senza vendite." L'agente legge la regola e la applica ogni volta. Ma chi lo dice?**

Se lavori con un agente AI come Claude Code, Codex o OpenCode, prima o poi gli darai delle *skill*: pagine di istruzioni che l'agente apre quando deve fare un certo lavoro, per esempio gestire la pubblicità, preparare un preventivo o leggere i risultati di un sondaggio. Sempre più spesso queste pagine le scrive un'altra AI, e di solito sono scritte bene. Il punto debole sono le regole che contengono: alcune hanno una fonte, altre sono soltanto ciò che il modello ricordava in quel momento. A leggerle, sembrano tutte uguali.

Says Who ("chi lo dice?") è una skill che migliora le altre skill. Elenca le regole su cui una skill basa le sue decisioni, si chiede da dove viene ciascuna, cerca fuori i dati che potrebbero smentirla e corregge soltanto quelle che i dati smentiscono. Alla fine ricevi la skill migliorata e una tabella con la prova di ogni regola, così puoi controllare e, se serve, non essere d'accordo.

Says Who fa parte del mio lavoro di ricerca al [DL Frontier Lab](https://danilolapegna.com/lab).

[English](README.md) · [Come si installa](#come-si-installa) · [Un esempio completo](examples/appointment-no-shows)

## Un numero sensato che scartava parole buone

Una delle skill con cui lavoro gestisce gli annunci di alcuni libri su Amazon. Lì si paga ogni clic, quindi a un certo punto bisogna decidere quando una parola chiave non conviene più. La skill aveva la sua risposta: dopo 15 clic senza ordini, la parola si esclude. Sembrava una regola prudente, e aveva già superato due revisioni interne.

Poi ho fatto il conto. Mettiamo che 6 clic su 100 portino a un ordine, che era il valore su cui stavo lavorando. Quante volte una parola del tutto buona resta senza nemmeno un ordine, solo per sfortuna?

<p align="center">
  <img src="assets/chance-it.png" width="880" alt="Curva della probabilità che una parola buona resti senza ordini, se 6 clic su 100 portano a un ordine: 40% dopo 15 clic, 16% dopo 30, 5% dopo 50.">
</p>

Con la regola dei 15 clic, una parola buona aveva il 40% di probabilità di essere scartata. A 50 clic la probabilità scende al 5%. Rileggere la skill non sarebbe servito a scoprirlo, perché la frase era scritta bene: era il numero a non essere mai stato verificato.

Al suo posto oggi non c'è un altro numero scelto a occhio, ma una formula: *3 diviso il tasso di conversione*. In statistica è nota come [*rule of three*](https://en.wikipedia.org/wiki/Rule_of_three_(statistics)), "regola del tre", e dà 50 clic se compra il 6% di chi clicca, 30 se compra il 10%. Per arrivarci ho confrontato 29 fonti esterne con i dati delle mie campagne, e ho scoperto che anche altre regole della stessa skill non avevano nessuna fonte.

## Una regola giusta scaduta senza avvisare

Un'altra skill spiega come usare i modelli AI sul cloud di Amazon tenendo i dati in Europa. Diceva di usare una sola regione e di vietare tutte le altre. A maggio 2026 era la scelta più prudente. A novembre i modelli più recenti si potevano raggiungere soltanto attraverso un profilo europeo, che distribuisce le richieste fra più regioni, e un'autorizzazione scritta come diceva la skill bloccava ogni chiamata.

Nella skill non era cambiata una virgola, e nessuno aveva ricevuto un avviso. Adesso accanto a quella regola ci sono la fonte, la data dell'ultimo controllo e quella del prossimo.

Questi sono due casi capitati a me, non un esperimento: raccontano perché questa skill esiste. Le prove che ho fatto sono [più avanti](#che-cosa-ho-misurato).

## Perché il modello non se ne accorge da solo

**Controlla con la stessa memoria con cui ha scritto.** Se chiedi a un modello se una sua regola è giusta, la regola gli sembrerà giusta per lo stesso motivo per cui l'ha scritta. La risposta deve arrivare da un'altra parte: uno studio pubblicato, una pagina ufficiale, un calcolo, i tuoi dati.

**Una skill può essere coerente e sbagliata.** Molti strumenti migliorano le skill cercando contraddizioni, istruzioni vaghe e passaggi mancanti. È un lavoro utile, ma questo problema non lo vede. Lo scrivono anche gli autori di uno di questi strumenti, SkillAxe, parlando dei suoi limiti: una skill può insegnare una strategia sbagliata alla radice e restare comunque coerente con sé stessa ([SkillAxe, 2026](https://arxiv.org/abs/2606.10546)).

**In una skill, una regola sbagliata fa più danni che in una chat.** In una chat leggi la risposta e puoi obiettare. Una skill invece viene applicata tutte le volte, da un agente che la considera un'istruzione. In SkillsBench, uno studio su 87 compiti, le skill curate da persone hanno alzato la percentuale di riuscita di tre agenti di 18-25 punti; quelle che i modelli si erano scritti da soli l'hanno abbassata di 8-12 punti, cioè hanno fatto peggio di nessuna skill. Leggendo le singole esecuzioni, gli autori hanno trovato più cause, e una è proprio questa: le assunzioni sbagliate diventano i muri portanti del lavoro, "wrong assumptions become load-bearing" ([SkillsBench, 2026](https://arxiv.org/abs/2602.12670)). Un altro studio ha esaminato 125 casi in cui una skill aveva fatto fallire un compito: in 46 aveva portato l'agente a usare un metodo, un valore o una regola sbagliata ([Agent Skills Can Be Harmful, 2026](https://arxiv.org/abs/2608.11888)).

**C'è però un limite a questo ragionamento, ed è bene conoscerlo.** Secondo un terzo studio, le skill aiutano soprattutto perché danno un buon procedimento, e solo di rado perché aggiungono conoscenze ([Demystifying Agent Skills, 2026](https://arxiv.org/abs/2608.14036)). Verificare ogni frase sarebbe quindi tempo sprecato. Says Who si concentra sulle regole che decidono qualcosa.

## Come funziona

<p align="center">
  <img src="assets/method-it.png" width="880" alt="Il percorso di una regola. 'Escludi una parola dopo 15 clic senza ordini' non ha una fonte, non ha dati e nessuno l'ha scelta. Con il 6% di conversione, una parola buona resta senza ordini per 15 clic il 40% delle volte. La correzione è 3 diviso la conversione, cioè 50 clic. Il caso che divide: a 20 clic la regola vecchia esclude una parola buona, la nuova la tiene.">
</p>

1. **Elenca le regole che decidono qualcosa.** Un piccolo programma trova le righe con numeri, limiti, "sempre", "meglio di", "buona pratica". Poi l'agente rilegge la skill e cerca le regole scritte senza parole di questo tipo. Se una regola può essere falsa senza che cambi nessuna decisione, viene lasciata fuori.
2. **Per ognuna chiede: chi lo dice?** Una regola può venire da una fonte, dai tuoi dati, da una scelta di qualcuno, oppure da nessuna parte. Le scelte non si toccano: se nel tuo sondaggio vuoi al massimo otto domande, sono affari tuoi.
3. **Cerca i dati che potrebbero smentirla.** Non una conferma, perché per quasi ogni regola esiste una pagina web che la ripete. Prima vengono i tuoi dati, poi un calcolo, poi gli studi originali e la documentazione ufficiale, aperti e letti.
4. **Dà un verdetto.** Confermata, sbagliata, dipende, nessun dato, scelta, non controllata. L'ultimo è importante: ciò che non è stato controllato viene scritto.
5. **Cambia il meno possibile.** Se un numero fisso dipende da qualcosa, diventa una formula, una condizione o una domanda. Ciò che era giusto resta com'era. Un numero senza fonte non viene mai sostituito con un altro numero senza fonte.
6. **Mette alla prova la correzione.** L'agente costruisce un caso in cui la regola vecchia e quella nuova danno risposte diverse, e stabilisce quale delle due ha ragione con qualcosa che non dipende da nessuna delle due. Se un caso così non esiste, la correzione non serve a niente e viene annullata.
7. **Consegna le prove.** La tabella resta insieme alla skill: chi la aprirà fra sei mesi potrà vedere da dove viene ogni regola e quando è stata controllata.

C'è anche una prova veloce che puoi fare da te, su qualunque regola. Raddoppia il numero, oppure dimezzalo, e rileggi la frase: "escludi dopo 30 clic", "escludi dopo 7". Se ti sembra altrettanto sensata, a convincerti era la frase, non il dato.

## Un esempio completo

Volevo provarla su qualcosa che non avessi preparato io. Ho chiesto quindi a un modello di scrivere una skill a memoria, senza accesso al web: come può una piccola attività, per esempio un parrucchiere o un fisioterapista, ridurre gli appuntamenti mancati. Il risultato era buono: prudente, pratico, con tanto di formula per capire se un cambiamento aveva funzionato. Non ci ho messo dentro nessun errore. Poi l'ho data a Says Who, in una sessione nuova che non ne sapeva niente.

Ha trovato dei consigli che non reggevano. Questo era il peggiore (la skill è in inglese, qui la traduco):

> **Prima:** "Concedi ad acconti e doppie prenotazioni altre 8 settimane, poi toglili se non hanno ancora dimostrato di funzionare."

Sembra buonsenso: se non riesci a dimostrare che una cosa funziona, la togli. Solo che la skill fa la verifica su 200 appuntamenti, e sono troppo pochi. Mettiamo che si perda un appuntamento su dieci e che chiedere un acconto riduca davvero le assenze del 30%: la verifica non se ne accorge l'85% delle volte. Anche con il doppio degli appuntamenti non se ne accorge il 72% delle volte, quindi chi segue la skill, il più delle volte, toglie un acconto che stava funzionando.

> **Dopo:** "Un risultato incerto non dimostra che la misura non funziona [...] Tieni gli acconti solo finché il confronto del passo 5 è a loro favore."

Queste sono cinque delle 21 righe della tabella che ha lasciato, una per ogni tipo di risposta:

| La skill diceva | Verdetto | Che cosa è venuto fuori |
|---|---|---|
| Con appuntamenti da 20 minuti si può prenotare due persone alla stessa ora | Sbagliata | Se manca il 15% dei clienti, il 72% delle volte si presentano tutti e due, e uno aspetta 20 minuti |
| Dal 5% di appuntamenti persi, far pagare una penale | Dipende | In uno [studio con assegnazione casuale](https://pmc.ncbi.nlm.nih.gov/articles/PMC5988103/) su 6.746 appuntamenti, una multa di 34 euro non ha cambiato niente. Altri studi danno risultati diversi |
| I promemoria riducono le assenze da un quarto a un terzo | Confermata | Due rassegne di studi hanno trovato il [25%](https://pmc.ncbi.nlm.nih.gov/articles/PMC5093388/) e il [34%](https://pmc.ncbi.nlm.nih.gov/articles/PMC3188816/) |
| I clienti nuovi non prenotano a più di 6 settimane | Nessun dato | Le attese lunghe si accompagnano a più assenze, ma niente indica proprio sei settimane. Ora è segnata come ipotesi |
| La prima assenza si perdona | Scelta | Decide chi ha l'attività. Lasciata com'era |

Nella skill sono cambiate cinque righe e se n'è aggiunta una. Tutto il resto è rimasto com'era.

Puoi leggere la skill [prima](examples/appointment-no-shows/before/SKILL.md), [dopo](examples/appointment-no-shows/after/SKILL.md) e [la tabella intera](examples/appointment-no-shows/after/references/evidence.md), tutte in inglese.

## Come capire se una skill funziona

Avere regole giuste è metà del lavoro. L'altra metà è scoprire se la skill fa davvero quello che deve. Per cominciare bastano tre domande, dalla più economica alla più costosa:

1. **Si apre quando deve?** L'agente decide se usare una skill leggendone il nome e la descrizione. Scrivi alcune richieste con le parole che userebbe una persona, metà che dovrebbero farla aprire e metà no, e prova ciascuna in una sessione nuova.
2. **Trova un errore messo apposta?** Prendi del materiale buono, inserisci un errore di cui conosci la risposta giusta e non dire niente. Poi riprova con lo stesso materiale senza errori: una skill che trova problemi dappertutto è inutile quanto una che non ne trova mai.
3. **Con e senza la skill, il risultato cambia?** Stesso compito e due sessioni nuove, una con la skill e una senza. Decidi prima che cosa conta come risultato giusto, e lascia giudicare a qualcun altro. Se non cambia nulla, il modello sapeva già farlo, e la skill gli fa solo leggere di più.

La breve guida [testing-a-skill.md](skills/says-who/references/testing-a-skill.md), in inglese, spiega come fare queste prove senza ingannarsi.

## Che cosa ho misurato

### Una skill, con e senza Says Who

Ho dato la skill sugli appuntamenti mancati allo stesso modello, Claude Opus 5.6, in due sessioni nuove che potevano usare il web. In una ho chiesto di usare Says Who. Nell'altra ho chiesto semplicemente di correggere ciò che era sbagliato e di spiegarmi perché. Una terza sessione, che non sapeva quale fosse quale, ha confrontato i due risultati e ha riaperto le fonti.

| | Richiesta semplice | Con Says Who |
|---|---|---|
| La regola che fa togliere gli acconti che funzionano | Rimasta: "i calcoli svolti sono tutti corretti" | Trovata e corretta |
| Il consiglio di prenotare due persone insieme negli appuntamenti da 20 minuti | Tenuto e scritto più chiaramente | Corretto |
| Regole con una fonte o un calcolo alle spalle | 0 | 11 |
| Regole della skill in contraddizione fra loro | 5 correzioni | Nessuna notata |
| Ricerche fatte e pagine aperte | 0 | 34 |
| Tempo e token | 1 minuto, 22.000 | 4 minuti, 94.000 |

Nel risultato della richiesta semplice c'è una frase che spiega perché questa skill esiste. Sull'effetto dei promemoria, il modello ha scritto che il dato "corrisponde a ciò che so delle ricerche, ma non l'ho controllato".

Il giudice è riuscito ad aprire quattro delle cinque fonti che aveva scelto, e tutte e quattro dicevano ciò che la tabella riporta. Ha trovato anche qualcosa che a Says Who era sfuggito: per esempio, la skill chiede un acconto ai clienti nuovi e intanto promette che "la prima volta offriamo noi", senza dire che fine fa l'acconto. Says Who guarda fuori dalla skill, e quindi può non accorgersi di due regole che si contraddicono al suo interno. Una revisione normale le vede più facilmente: conviene chiedere tutte e due.

### Lo stesso metodo, nella skill che uso io

Ho aggiunto questo metodo alla skill con cui miglioro le altre, e ho confrontato la versione vecchia e quella nuova sugli stessi casi. Casi e risposte giuste li ho scritti prima di toccare la skill. Chi giudicava non sapeva quale versione avesse davanti.

| Caso | Senza il metodo | Con il metodo |
|---|---|---|
| La mia skill per gli annunci su Amazon, con 11 regole che sapevo già sbagliate | 6 corrette | 9 corrette |
| Due skill brevi, con un errore messo apposta in ciascuna | 2 corrette, prove esterne per una sola, e parziali | 2 corrette, prove esterne per entrambe |
| Una skill sana, per vedere se peggiora | Non peggiora | Non peggiora |
| Una skill più lunga, con 8 errori messi apposta (giudicata da me, sapendo quale fosse quale) | 8 corretti | 8 corretti |

Un modello potente, quindi, gli errori più noti li trova già da solo. Il metodo serve per quelli che sembrano ragionevoli, e lascia le prove di ciò che ha cambiato.

**Quanto fidarsi di questi numeri.** Ogni caso è stato provato una volta sola per versione, quindi il caso ha la sua parte: una differenza come 9 contro 6 può uscire per puro caso circa una volta su tre (test esatto di Fisher, p = 0,36). Sulla skill degli annunci, inoltre, la versione nuova ha introdotto quattro affermazioni senza fonte, contro due della vecchia. Per questo il programma ha ora un comando che mostra ogni numero portato da una correzione. Le prove le ho fatte solo con Claude Code. Con Codex e OpenCode ho controllato che la skill, una volta installata, venga trovata, non quanto lavori bene.

## Come si installa

Copia la cartella della skill dove il tuo agente cerca le skill:

| Agente | In un solo progetto | In tutti i tuoi progetti |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| OpenCode | `.opencode/skills/` | `~/.config/opencode/skills/` |

```bash
git clone https://github.com/danilolapegna/says-who
mkdir -p .claude/skills && cp -r says-who/skills/says-who .claude/skills/
```

Se non hai mai usato il terminale, puoi chiederlo direttamente all'agente: "installa la skill che trovi in questa cartella", indicandogli la cartella che hai scaricato.

Poi apri una sessione nuova, in un progetto che contiene almeno una skill, e chiedi:

> Usa says-who sulla mia skill appointment-no-shows.

Per cercare le fonti serve l'accesso al web, e per il piccolo programma serve Python 3. Senza web la skill fa comunque i calcoli e segna il resto come "non controllato". Le istruzioni della skill sono in inglese, ma l'agente ti risponde nella lingua in cui gli scrivi.

## I limiti, detti chiaramente

- **Riduce le regole senza fondamento, non certifica una skill.** Una fonte può essere sbagliata, vecchia o riguardare un caso diverso dal tuo, e l'agente può leggerla male. La tabella serve a questo: apri i collegamenti delle regole a cui tieni.
- **Il programma controlla che la prova ci sia, non che sia vera.**
- **Costa tempo e token**, perché l'agente legge le fonti invece di andare a memoria: nell'esempio, circa quattro volte una richiesta semplice. Conviene per le skill che decidono qualcosa, non per una che rinomina dei file.
- **Non cerca le contraddizioni fra una regola e l'altra.** Per quelle, chiedi anche una revisione normale.
- **Molte regole non hanno dietro dati solidi.** In questi casi la risposta onesta è "è un'ipotesi, ed ecco come verificarla", e la regola resta.
- **Per legge, salute e denaro, una tabella non sostituisce un professionista.** La skill indica i punti in cui ne serve uno.

## Progetti vicini

Altre persone lavorano su problemi simili e, a seconda del tuo, potresti trovarti meglio con i loro strumenti. [load-bearing](https://github.com/danshapiro/skill-load-bearing) controlla le assunzioni di un piano di programmazione prima che venga realizzato. [skill-writer](https://github.com/getsentry/skills), di Sentry, raccoglie le fonti mentre scrivi una skill nuova. [Touchstone](https://github.com/devdacian/touchstone) migliora le skill con revisioni ripetute, affidate a modelli di famiglie diverse. [SkillOpt](https://github.com/microsoft/SkillOpt), di Microsoft, ottimizza una skill in automatico quando hai dei compiti con un punteggio. [skill-creator](https://github.com/anthropics/skills), di Anthropic, ti aiuta a scriverne una e a confrontarne le versioni: se non hai ancora nessuna skill, è un buon punto di partenza.

## Licenza

MIT · Danilo Lapegna
