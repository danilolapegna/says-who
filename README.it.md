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

Says Who ("chi lo dice?") è una skill che migliora le altre skill. Elenca le regole su cui una skill basa le sue decisioni, si chiede da dove viene ciascuna e cerca fuori i dati che potrebbero smentirla. Poi cambia ciò che le prove danno motivo di cambiare. Alla fine ricevi la skill migliorata e una tabella che per ogni regola riporta la prova, o dice che una prova non c'è. Così puoi controllare e, se serve, non essere d'accordo.

Lavora sulle skill che hai già. Se non ne hai ancora nessuna, puoi [provarla su quella dell'esempio](#come-si-installa-e-si-prova).

Says Who fa parte del mio lavoro di ricerca al [DL Frontier Lab](https://danilolapegna.com/lab).

[English](README.md) · [Come si installa e si prova](#come-si-installa-e-si-prova) · [Un esempio completo](examples/appointment-no-shows)

## Un numero sensato che scartava parole buone

Una delle skill con cui lavoro gestisce gli annunci di alcuni libri su Amazon. Si scelgono le parole che fanno comparire l'annuncio e si paga ogni clic, quindi a un certo punto bisogna decidere quando una parola non conviene più. La skill aveva la sua risposta: dopo 15 clic senza ordini, la parola si esclude. Sembrava una regola prudente, e due revisioni complete della skill l'avevano lasciata passare.

Poi ho fatto il conto. Mettiamo che 6 clic su 100 portino a un ordine, che era il valore su cui stavo lavorando. Quante volte una parola del tutto buona resta senza nemmeno un ordine, solo per sfortuna?

<p align="center">
  <img src="assets/chance-it.png" width="880" alt="Curva della probabilità che una parola buona resti senza ordini, se 6 clic su 100 portano a un ordine: 40% dopo 15 clic, 16% dopo 30, 5% dopo 50.">
</p>

Con la regola dei 15 clic, una parola buona aveva il 40% di probabilità di essere scartata. A 50 clic la probabilità scende al 5%. Rileggere la skill non sarebbe servito a scoprirlo, perché la frase era scritta bene: era il numero a non essere mai stato verificato.

Al suo posto oggi non c'è un altro numero scelto a occhio, ma una formula: 3 diviso il tasso di conversione, cioè la quota di clic che finisce in un ordine. Se compra il 6% di chi clicca, fa 3 ÷ 0,06, cioè 50 clic; se compra il 10%, ne bastano 30. In statistica si chiama [*rule of three*](https://en.wikipedia.org/wiki/Rule_of_three_(statistics)), "regola del tre".

## Una regola giusta che nel frattempo è scaduta

Un'altra skill spiega come usare i modelli AI sul cloud di Amazon tenendo i dati in Europa. Diceva all'agente di usare i centri dati di una sola area e di vietare tutti gli altri. A maggio 2026 era la scelta più prudente. A novembre i modelli più recenti si potevano usare soltanto attraverso un servizio europeo che distribuisce le richieste fra più aree, e a chi seguiva la skill ogni richiesta veniva rifiutata.

Nella skill nessuno aveva toccato una virgola, e non era arrivato nessun avviso. Adesso accanto a quella regola ci sono la fonte, la data dell'ultimo controllo e quella del prossimo.

Questi due casi spiegano perché ho fatto questa skill, non dimostrano che funzioni. Le prove che ho fatto sono [più avanti](#che-cosa-ho-misurato).

## Perché il modello non se ne accorge da solo

**Controlla con la stessa memoria con cui ha scritto.** Se chiedi a un modello se una sua regola è giusta, la regola gli sembrerà giusta per lo stesso motivo per cui l'ha scritta. La risposta deve arrivare da un'altra parte: uno studio pubblicato, una pagina ufficiale, un calcolo, i tuoi dati.

**Una skill può essere coerente e sbagliata.** Molti strumenti migliorano le skill cercando contraddizioni, istruzioni vaghe e passaggi mancanti. È un lavoro utile, ma questo problema non lo vede. Lo scrivono anche gli autori di uno di questi strumenti, SkillAxe, parlando dei suoi limiti: una skill può insegnare una strategia sbagliata alla radice e restare comunque coerente con sé stessa ([SkillAxe, 2026](https://arxiv.org/abs/2606.10546)).

**In una skill, una regola sbagliata fa più danni che in una chat.** In una chat leggi la risposta e puoi obiettare. Una skill invece viene applicata tutte le volte, da un agente che la considera un'istruzione. In SkillsBench, uno studio su 87 compiti, le skill curate da persone hanno alzato di 18-25 punti la percentuale di riuscita di tre agenti. Quelle che i modelli si erano scritti da soli l'hanno abbassata di 8-12 punti: era meglio non averne nessuna. Gli autori hanno trovato più cause, e una è proprio questa: se il modello parte da un'idea sbagliata e la scrive nella skill, tutto il lavoro finisce per poggiarci sopra ([SkillsBench, 2026](https://arxiv.org/abs/2602.12670)).

**Verificare ogni frase, però, sarebbe tempo sprecato.** Secondo un altro studio, le skill aiutano soprattutto perché danno un buon procedimento, e solo di rado perché aggiungono conoscenze ([Demystifying Agent Skills, 2026](https://arxiv.org/abs/2608.14036)). Per questo Says Who guarda soltanto le regole che decidono qualcosa.

## Come funziona

<p align="center">
  <img src="assets/method-it.png" width="880" alt="Il percorso di una regola. 'Escludi una parola dopo 15 clic senza ordini' non ha una fonte, non ha dati e nessuno l'ha scelta. Con il 6% di conversione, una parola buona resta senza ordini per 15 clic il 40% delle volte. La correzione è 3 diviso la conversione, cioè 50 clic. Il caso che decide: a 20 clic la regola vecchia esclude una parola buona, la nuova la tiene.">
</p>

1. **Elenca le regole che decidono qualcosa.** Un piccolo programma trova le righe con numeri, limiti, "sempre", "meglio di", "buona pratica". Poi l'agente rilegge la skill e cerca le regole scritte senza parole di questo tipo. Se una regola può essere falsa senza che cambi nessuna decisione, viene lasciata fuori.
2. **Per ognuna chiede: chi lo dice?** Una regola può venire da una fonte, dai tuoi dati, da una scelta di qualcuno, oppure da nessuna parte. Le scelte non si toccano: se nel tuo sondaggio vuoi al massimo otto domande, sono affari tuoi.
3. **Cerca i dati che potrebbero smentirla.** Non una conferma, perché per quasi ogni regola esiste una pagina web che la ripete. Prima vengono i tuoi dati, poi un calcolo, poi gli studi originali e la documentazione ufficiale, aperti e letti.
4. **Dà un verdetto.** Confermata, sbagliata, dipende, nessun dato, scelta, non controllata. L'ultimo è importante: ciò che non è stato controllato viene scritto.
5. **Cambia il meno possibile.** Se un numero fisso dipende da qualcosa, diventa una formula, una condizione o una domanda. Ciò che era giusto resta com'era. L'agente ha l'istruzione di non sostituire mai un numero senza fonte con un altro numero senza fonte, e un comando del programma elenca tutti i numeri che la correzione ha introdotto, così puoi controllare anche tu.
6. **Cerca un caso in cui le due regole danno risposte diverse.** Lì si vede quale ha ragione, e a stabilirlo è qualcosa che non dipende da nessuna delle due. Se un caso così non esiste, la correzione non serve a niente e viene annullata.
7. **Consegna le prove.** La tabella resta insieme alla skill: chi la aprirà fra sei mesi potrà vedere da dove viene ogni regola e quando è stata controllata.

C'è anche una prova veloce che puoi fare da te, su qualunque regola. Raddoppia il numero, oppure dimezzalo, e rileggi la frase: "escludi dopo 30 clic", "escludi dopo 7". Se ti sembra altrettanto sensata, a convincerti era la frase, non il dato.

## Un esempio completo

Volevo provarla su qualcosa che non avessi preparato io. Ho chiesto quindi a un modello di scrivere una skill a memoria, senza accesso al web: come può una piccola attività, per esempio un parrucchiere o un fisioterapista, ridurre gli appuntamenti mancati. Il risultato era buono: prudente, pratico, con tanto di formula per capire se un cambiamento aveva funzionato. Non ci ho messo dentro nessun errore. Poi l'ho data a Says Who, in una chat nuova che non ne sapeva niente.

Ha trovato dei consigli che non reggevano. Questo era il peggiore (la skill è in inglese, qui la traduco):

> **Prima:** "Se il risultato non è chiaro, tieni i promemoria, che costano poco. Concedi ad acconti e doppie prenotazioni altre 8 settimane, poi toglili se non hanno ancora dimostrato di funzionare."

Sembra buonsenso: se non riesci a dimostrare che una cosa funziona, la togli. Solo che la skill confronta 200 appuntamenti prima del cambiamento e 200 dopo, e sono troppo pochi. Mettiamo che se ne perda uno su dieci, e che chiedere un acconto riduca davvero le perdite del 30%. L'85% delle volte la verifica non si accorge del miglioramento. Con il doppio degli appuntamenti non se ne accorge comunque il 72% delle volte. Chi si trova in questa situazione e segue la skill, quindi, di solito toglie un acconto che stava funzionando.

> **Dopo:** "Un risultato incerto non dimostra che la misura non funziona: [...] Tieni i promemoria, che costano poco. Tieni gli acconti solo finché il confronto del passo 5 è a loro favore."

Il passo 5 confronta gli appuntamenti salvati con le prenotazioni perse per colpa dell'acconto.

La tabella che ha lasciato ha 21 righe: 3 regole sbagliate, 3 che dipendono da qualcosa, 5 confermate, 7 per cui non ha trovato dati solidi in un senso o nell'altro, 2 scelte e 1 non controllata. Eccone cinque:

| La skill diceva | Verdetto | Che cosa è venuto fuori |
|---|---|---|
| Come ultima risorsa, con appuntamenti da 20 minuti o meno, si possono prenotare due persone alla stessa ora | Sbagliata | Se manca il 15% dei clienti, il 72% delle volte si presentano tutti e due, e uno aspetta 20 minuti. La skill stessa ne ammette al massimo 15 |
| Dal 5% di appuntamenti persi, far pagare una penale | Dipende | In uno [studio con assegnazione casuale](https://pmc.ncbi.nlm.nih.gov/articles/PMC5988103/), in un ambulatorio dove le assenze erano già al 5%, una multa di 34 euro non ha cambiato niente. Altri studi danno risultati diversi |
| I promemoria riducono le assenze da un quarto a un terzo | Confermata | Due rassegne di studi hanno trovato il [25%](https://pmc.ncbi.nlm.nih.gov/articles/PMC5093388/) e il [34%](https://pmc.ncbi.nlm.nih.gov/articles/PMC3188816/) |
| I clienti nuovi non prenotano con più di 6 settimane di anticipo | Nessun dato | Le attese lunghe si accompagnano a più assenze, ma niente indica proprio sei settimane. Ora è segnata come ipotesi |
| La prima assenza si perdona | Scelta | Decide chi ha l'attività. Lasciata com'era |

Nella skill sono cambiate cinque righe e se n'è aggiunta una. Tutto il resto è rimasto com'era.

Puoi leggere la skill [prima](examples/appointment-no-shows/before/SKILL.md) e [dopo](examples/appointment-no-shows/after/SKILL.md), e [la tabella intera](examples/appointment-no-shows/after/references/evidence.md). Sono in inglese.

## Che cosa ho misurato

### La stessa skill, con e senza Says Who

Ho dato la skill sugli appuntamenti mancati allo stesso modello, Claude Opus 5.6, in due chat nuove che potevano usare il web. In una ho chiesto di usare Says Who. Nell'altra ho chiesto semplicemente di correggere ciò che era sbagliato e di spiegarmi perché. Una terza chat, che non sapeva quale fosse quale, ha confrontato i due risultati e ha riaperto alcune delle fonti.

| | Richiesta semplice | Con Says Who |
|---|---|---|
| La regola che fa togliere gli acconti che funzionano | Rimasta: "i calcoli svolti sono tutti corretti" | Trovata e corretta |
| Il consiglio di prenotare due persone insieme negli appuntamenti da 20 minuti | Tenuto e scritto più chiaramente | Corretto |
| Verdetti sostenuti da una fonte o da un calcolo | 0 | 11 su 21 |
| Mancanze e contraddizioni dentro la skill | 5 interventi, uno nella direzione sbagliata | 1 notata |
| Ricerche fatte e pagine aperte | 0 | 34 |
| Tempo | 1 minuto | 4 minuti |

Sull'effetto dei promemoria, la richiesta semplice si è chiusa così: il dato "corrisponde a ciò che so delle ricerche, ma non l'ho controllato". Questa skill esiste per quella frase.

Il giudice ha scelto cinque fonti. Quattro dicevano ciò che la tabella riporta, la quinta non si è aperta. Ha trovato anche qualcosa che a Says Who era sfuggito: per esempio, la skill chiede un acconto ai clienti nuovi e intanto promette che "la prima volta offriamo noi", senza dire che fine fa l'acconto. Says Who guarda fuori dalla skill, e quindi può non accorgersi di due regole che si contraddicono al suo interno. Per quelle, chiedi anche una revisione normale.

Non serve credermi sulla parola: [le risposte delle due chat e il rapporto del giudice](examples/appointment-no-shows/comparison) sono nell'esempio, senza ritocchi, in inglese.

### Le prove precedenti, su altre skill

All'inizio il metodo l'ho provato dentro una skill privata con cui tengo in ordine le mie, scrivendo prima i casi e le risposte giuste. Sulla mia skill per gli annunci di Amazon, dove conoscevo già 11 regole sbagliate, ne ha corrette 9; senza il metodo, 6. Su due skill brevi, con un errore messo apposta in ciascuna, l'errore l'hanno corretto entrambe le versioni, ma solo quella con il metodo ha portato prove esterne in tutti e due i casi. Su una skill più lunga, con otto errori, hanno pareggiato, otto a otto, ma quella l'ho giudicata io, sapendo quale versione fosse quale. Una skill sana non è peggiorata con nessuna delle due.

Un modello potente, quindi, molti errori li trova già da solo, e questi numeri sono troppo piccoli per dire quanto aggiunge il metodo. Ogni caso è stato provato una volta sola per versione, e una differenza come 9 contro 6 capita circa una volta su tre anche fra due versioni che valgono uguale. Ciò che il metodo ti lascia sono le prove, e quelle le puoi controllare.

Ho fatto tutte queste prove con Claude Code. Con Codex e OpenCode ho verificato che la skill, una volta installata, venga trovata, non quanto lavori bene.

## Come si installa e si prova

**Se non usi il terminale.** In questa pagina premi il pulsante verde *Code*, poi *Download ZIP*, e apri il file scaricato. Poi apri il tuo agente nella cartella di un progetto e scrivi:

> Installa in questo progetto la skill che trovi in Download/says-who-main/skills/says-who.

Per provarla sull'esempio aggiungi: "e installa Download/says-who-main/examples/appointment-no-shows/before come skill con il nome appointment-no-shows".

**Se usi il terminale.** Queste righe valgono per Claude Code, dalla cartella del tuo progetto. L'ultima porta dentro la skill dell'esempio: se ne hai una tua, puoi saltarla.

```bash
git clone https://github.com/danilolapegna/says-who
mkdir -p .claude/skills
cp -r says-who/skills/says-who .claude/skills/
cp -r says-who/examples/appointment-no-shows/before .claude/skills/appointment-no-shows
```

Con gli altri agenti cambia solo la cartella:

| Agente | In un solo progetto | In tutti i tuoi progetti |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| OpenCode | `.opencode/skills/` | `~/.config/opencode/skills/` |

**Poi** apri una chat nuova in quel progetto e chiedi:

> Usa says-who sulla mia skill appointment-no-shows.

**Che cosa serve.** L'accesso al web per cercare le fonti e Python 3 per il piccolo programma. Senza web la skill fa comunque i calcoli e segna il resto come "non controllato". Senza Python, l'agente compila la tabella a mano. Le istruzioni sono in inglese, ma l'agente ti risponde nella lingua in cui gli scrivi.

**Che cosa succede alla tua skill.** Viene corretta lì dov'è. L'agente ha l'istruzione di conservare prima una copia dell'originale, ma se a quella skill tieni, copiane tu la cartella prima di cominciare.

**Quanto costa.** Gli agenti contano ciò che leggono e scrivono in *token*, cioè pezzi di parole, e il tuo abbonamento o la tua spesa dipendono da quanti ne usi. L'esempio ne ha consumati circa 94.000, contro i 22.000 della richiesta semplice. Per chi paga a consumo sono circa 1,30 dollari contro 0,30. Con un abbonamento non paghi niente in più, ma consumi una parte dei tuoi limiti. Una skill più lunga costa di più, quindi conviene usarla sulle skill che decidono qualcosa, non su una che rinomina dei file.

## Come capire se una skill funziona

Avere regole giuste è metà del lavoro. L'altra metà è scoprire se la skill fa davvero quello che deve, e per cominciare bastano tre domande. Si apre quando serve, e solo allora? Trova un errore messo apposta, e tace quando errori non ce ne sono? Il risultato è diverso da quello che lo stesso modello ottiene senza la skill?

La breve guida [testing-a-skill.md](skills/says-who/references/testing-a-skill.md), in inglese, spiega come fare le tre prove senza ingannarsi, dalla più economica alla più costosa.

## I limiti

- **Riduce le regole senza fondamento, non certifica una skill.** Una fonte può essere sbagliata, vecchia o riguardare un caso diverso dal tuo, e l'agente può leggerla male. La tabella serve a questo: apri i collegamenti delle regole a cui tieni.
- **Il programma controlla che la prova ci sia, non che sia vera.**
- **Può introdurre a sua volta affermazioni senza fonte.** Nella skill degli annunci su Amazon ne ha aggiunte quattro, contro le due della versione senza il metodo. Per questo ora il programma elenca i numeri introdotti da una correzione.
- **Molte regole non hanno dietro dati solidi.** In questi casi la risposta onesta è "è un'ipotesi, ed ecco come verificarla", e la regola resta.
- **Per legge, salute e denaro, una tabella non sostituisce un professionista.** La skill indica i punti in cui ne serve uno.

## Progetti vicini

Altre persone lavorano su problemi simili e, a seconda del tuo, potresti trovarti meglio con i loro strumenti. [load-bearing](https://github.com/danshapiro/skill-load-bearing) controlla le ipotesi su cui si regge un piano di programmazione, prima che venga realizzato. [skill-writer](https://github.com/getsentry/skills), di Sentry, raccoglie le fonti mentre scrivi una skill nuova. [Touchstone](https://github.com/devdacian/touchstone) migliora le skill con revisioni ripetute, affidate a modelli diversi. [skill-creator](https://github.com/anthropics/skills), di Anthropic, ti aiuta a scriverne una e a confrontarne le versioni: se non hai ancora nessuna skill, è un buon punto di partenza.

## Licenza

MIT · Danilo Lapegna
