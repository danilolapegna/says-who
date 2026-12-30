<p align="center">
  <img src="assets/hero-it.png" width="880" alt="Tre regole di una skill, scritte tutte con la stessa sicurezza, messe alla prova con la domanda 'chi lo dice?'. La prima, 'escludi dopo 15 clic', era sbagliata e diventa '3 diviso la conversione'. La seconda è una scelta tua. La terza non ha dati e viene segnata come ipotesi.">
</p>

<p align="center">
  <img alt="Formato: Agent Skills" src="https://img.shields.io/badge/formato-Agent%20Skills-7a5f1c?labelColor=17191e">
  <img alt="Compatibile con Claude Code, Codex, OpenCode" src="https://img.shields.io/badge/compatibile%20con-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20OpenCode-7a5f1c?labelColor=17191e">
  <img alt="Licenza: MIT" src="https://img.shields.io/badge/licenza-MIT-7a5f1c?labelColor=17191e">
</p>

# Says Who: controlla ciò che le skill del tuo agente danno per scontato

**"Togli dalla pubblicità una parola chiave dopo 15 clic senza vendite." L'agente legge la regola e la applica ogni volta. Ma chi lo dice?**

Se lavori con un agente AI, cioè uno di quei programmi che svolgono dei compiti al posto tuo sul computer, come Claude Code, Codex o OpenCode, prima o poi gli darai delle *skill*: pagine di istruzioni che l'agente apre quando deve fare un certo lavoro, per esempio gestire la pubblicità, preparare un preventivo o leggere i risultati di un sondaggio. Sempre più spesso queste pagine le scrive un'altra AI, e di solito sono scritte bene. Il punto debole sono le regole che contengono: alcune hanno una fonte, altre sono soltanto ciò che l'AI che le ha scritte ricordava in quel momento. A leggerle, sembrano tutte uguali.

Says Who ("chi lo dice?") è una skill che migliora le altre skill. Elenca le regole su cui una skill basa le sue decisioni, si chiede da dove viene ciascuna e cerca fuori i dati che potrebbero smentirla. Poi corregge quelle che non reggono e segna come ipotesi quelle per cui non ha trovato prove. Alla fine ricevi la skill migliorata e una tabella che per ogni regola riporta la prova, o dice che una prova non c'è: così puoi giudicare da te.

Lavora sulle skill che hai già. Se non ne hai ancora nessuna, puoi [provarla su quella dell'esempio](#come-si-installa-e-si-prova).

Says Who fa parte del mio lavoro di ricerca al [DL Frontier Lab](https://delightfulailabs.com/lab).

[English](README.md) · [Come si installa e si prova](#come-si-installa-e-si-prova) · [Un esempio completo](examples/appointment-no-shows)

## Un numero sensato che scartava parole buone

Una delle skill con cui lavoro gestisce gli annunci di alcuni libri su Amazon. Si scelgono le *parole chiave*, cioè le ricerche che fanno comparire l'annuncio, e si paga ogni clic: a un certo punto bisogna decidere quando una parola non conviene più. La skill aveva la sua risposta: dopo 15 clic senza ordini, la parola si esclude. Sembrava una regola prudente, e due revisioni complete della skill l'avevano lasciata passare.

Poi ho fatto il conto. Mettiamo che 6 clic su 100 portino a un ordine, che era il valore su cui stavo lavorando. Quante volte una parola del tutto buona resta senza nemmeno un ordine, solo per sfortuna?

<p align="center">
  <img src="assets/chance-it.png" width="880" alt="Curva della probabilità che una parola buona resti senza ordini, se 6 clic su 100 portano a un ordine: 40% dopo 15 clic, 16% dopo 30, 5% dopo 50.">
</p>

Con la regola dei 15 clic, una parola buona aveva il 40% di probabilità di essere scartata. A 50 clic la probabilità scende al 5%. Rileggere la skill non sarebbe servito a scoprirlo, perché la frase era scritta bene: era il numero a non essere mai stato verificato.

Al posto del numero fisso oggi c'è una formula: 3 diviso il tasso di conversione, cioè la quota di clic che finisce in un ordine. Se compra il 6% di chi clicca, fa 3 ÷ 0,06, cioè 50 clic; se compra il 10%, ne bastano 30. In statistica si chiama [*rule of three*](https://en.wikipedia.org/wiki/Rule_of_three_(statistics)), "regola del tre". Anche così, una parola buona su venti viene scartata per errore. Quel 5% è una scelta, e se ne può fare un'altra: per scendere all'1%, al posto di 3 si mette 4,6.

## Una regola giusta che nel frattempo è scaduta

Un'altra skill spiega come usare i modelli AI sui server di Amazon tenendo i dati in Europa. Diceva all'agente di usare i server di una sola sede e di vietare tutti gli altri. A maggio 2026 era la scelta più prudente. A novembre i modelli più recenti funzionavano soltanto distribuendo le richieste fra più sedi europee, e a chi seguiva la skill ogni richiesta veniva rifiutata. Nella skill nessuno aveva toccato una virgola, e non era arrivato nessun avviso. Adesso accanto a quella regola ci sono la fonte, la data dell'ultimo controllo e quella del prossimo.

Questi due casi spiegano perché ho fatto questa skill, non dimostrano che funzioni. Le prove che ho fatto sono [più avanti](#che-cosa-ho-misurato).

## Perché il modello non se ne accorge da solo

**Controlla con la stessa memoria con cui ha scritto.** Il modello è l'AI che fa funzionare il tuo agente. Se gli chiedi se una sua regola è giusta, la regola gli sembrerà giusta per lo stesso motivo per cui l'ha scritta. La risposta deve arrivare da un'altra parte: uno studio pubblicato, una pagina ufficiale, un calcolo, i tuoi dati.

**Una skill può essere coerente e sbagliata.** Molti strumenti migliorano le skill cercando contraddizioni, istruzioni vaghe e passaggi mancanti. È un lavoro utile, ma questo problema non lo vede. Lo scrivono anche gli autori di uno di questi strumenti, SkillAxe, parlando dei suoi limiti: una skill può insegnare una strategia sbagliata alla radice e restare comunque coerente con sé stessa ([SkillAxe, 2026](https://arxiv.org/abs/2606.10546)).

**In una skill, una regola sbagliata fa più danni che in una chat.** In una chat leggi la risposta e puoi obiettare. Una skill invece viene applicata tutte le volte, da un agente che la considera un'istruzione. In SkillsBench, uno studio su 87 compiti, le skill preparate da persone hanno alzato di 18-25 punti la percentuale di riuscita di tre agenti. Quelle che i modelli si erano scritti da soli l'hanno abbassata di 8-12 punti: era meglio non averne nessuna. Gli autori hanno riletto una per una alcune prove e hanno trovato tre cause: alcune di quelle skill non venivano mai aperte, scriverle toglieva tempo al compito, e quelle usate fissavano delle ipotesi sbagliate, su cui poi l'agente si basava ([SkillsBench, 2026](https://arxiv.org/abs/2602.12670)).

## Come funziona

<p align="center">
  <img src="assets/method-it.png" width="880" alt="Il percorso di una regola. 'Escludi una parola dopo 15 clic senza ordini' non ha una fonte, non ha dati e nessuno l'ha scelta. Con il 6% di conversione, una parola buona resta senza ordini per 15 clic il 40% delle volte. La correzione è 3 diviso la conversione, cioè 50 clic. Il caso che decide: a 20 clic la regola vecchia esclude una parola buona, la nuova la tiene.">
</p>

1. **Elenca le regole che decidono qualcosa.** Un piccolo programma trova le righe con numeri, limiti, "sempre", "buona pratica", in italiano e in inglese (in altre lingue riconosce poco più delle cifre). Poi l'agente rilegge la skill e cerca le regole scritte senza parole di questo tipo.
2. **Per ognuna chiede: chi lo dice?** Una fonte, i tuoi dati, una scelta di qualcuno, oppure nessuno. Le scelte non si toccano: se nel tuo sondaggio vuoi al massimo otto domande, decidi tu.
3. **Cerca i dati che potrebbero smentirla.** Non una conferma, perché per quasi ogni regola esiste una pagina web che la ripete. Prima vengono i tuoi dati, poi un calcolo, poi gli studi originali e la documentazione ufficiale. Se l'agente ha potuto leggere solo il riassunto, la tabella lo dice.
4. **Dà un verdetto.** Confermata, sbagliata, dipende, nessun dato, scelta o non controllata.
5. **Cambia il meno possibile.** Se un numero fisso dipende da qualcosa, diventa una formula, una condizione o una domanda. Poi il programma elenca le righe cambiate che contengono un numero nuovo (nei file `.md`, cioè nelle pagine di istruzioni), perché anche una correzione può portarsi dietro un'ipotesi.
6. **Cerca un caso in cui la regola vecchia e la nuova danno risposte diverse,** e guarda quale ha ragione. Se un caso così non esiste, la correzione non serve a niente e viene annullata.
7. **Lascia la tabella insieme alla skill:** chi la aprirà fra sei mesi potrà vedere da dove viene ogni regola e quando è stata controllata.

L'idea puoi provarla da te, su qualunque regola. Raddoppia il numero, oppure dimezzalo: "escludi dopo 30 clic", "escludi dopo 7". Se la frase ti sembra altrettanto sensata, a convincerti era la frase, non il dato.

## Un esempio completo

Volevo provarla su qualcosa che non avessi preparato io. Ho chiesto quindi a un modello di scrivere una skill a memoria, senza accesso al web: come può una piccola attività, per esempio un parrucchiere o un fisioterapista, ridurre gli appuntamenti mancati. Il risultato era prudente e pratico, e non ci ho messo dentro nessun errore. Poi l'ho data a Says Who, in una chat nuova che non ne sapeva niente.

Ha trovato dei consigli che non reggevano. Questo era il peggiore (la skill è in inglese, qui la traduco):

> **Prima:** "Se il risultato non è chiaro, tieni i promemoria, che costano poco. Concedi ad acconti e doppie prenotazioni altre 8 settimane, poi toglili se non hanno ancora dimostrato di funzionare."

Sembra buonsenso: se non riesci a dimostrare che una cosa funziona, la togli. Solo che per la verifica la skill si accontenta di 200 appuntamenti prima del cambiamento e 200 dopo, e sono troppo pochi. Mettiamo che se ne perda uno su dieci, e che chiedere un acconto riduca davvero le perdite del 30%. L'85% delle volte la verifica non si accorge del miglioramento. Con il doppio degli appuntamenti non se ne accorge comunque il 72% delle volte. Chi si trova in questa situazione e segue la skill, quindi, di solito toglie un acconto che stava funzionando.

> **Dopo:** "Un risultato incerto non dimostra che la misura non funziona: [...] Tieni i promemoria, che costano poco. Tieni gli acconti solo finché il confronto del passo 5 è a loro favore."

Il passo 5 confronta gli appuntamenti salvati con le prenotazioni perse per colpa dell'acconto.

La tabella che ha lasciato ha 21 righe: 3 regole o esempi sbagliati, 3 che dipendono da qualcosa, 5 confermate, 7 per cui non ha trovato dati solidi in un senso o nell'altro, 2 scelte e 1 non controllata. Delle 7 senza dati, cinque ora sono segnate come ipotesi anche nella skill. Dovevano esserlo anche le altre due: la frase sulle cure urgenti è stata soltanto ammorbidita, e l'orario preciso dei promemoria è rimasto com'era, con una nota nella tabella. Ecco cinque righe:

| La skill diceva | Verdetto | Che cosa è venuto fuori |
|---|---|---|
| Come ultima risorsa, si possono prenotare due clienti alla stessa ora se gli appuntamenti durano al massimo 20 minuti | Sbagliata | Se il 15% dei clienti non si presenta, il 72% delle volte arrivano tutti e due, e uno aspetta 20 minuti. La skill stessa dice di smettere se un'attesa supera i 15 minuti due volte in un mese |
| Dal 5% di appuntamenti persi, far pagare una penale | Dipende | In uno [studio che estraeva a sorte chi rischiava la multa](https://pmc.ncbi.nlm.nih.gov/articles/PMC5988103/), in un ambulatorio dove le assenze erano già al 5%, 34 euro non hanno cambiato niente. Altri studi danno risultati diversi. La tabella non dice che solo una multa su cinque è stata pagata |
| I promemoria riducono le assenze da un quarto a un terzo | Confermata | Due rassegne di studi hanno trovato il [25%](https://pmc.ncbi.nlm.nih.gov/articles/PMC5093388/) e il [34%](https://pmc.ncbi.nlm.nih.gov/articles/PMC3188816/) |
| I clienti nuovi non prenotano con più di 6 settimane di anticipo | Nessun dato | Le attese lunghe si accompagnano a più assenze, ma niente indica proprio sei settimane. Ora è segnata come ipotesi |
| La prima assenza si perdona | Scelta | Decide chi ha l'attività. Lasciata com'era |

Nella skill sono cambiate cinque righe e se n'è aggiunta una. Tutto il resto è rimasto com'era.

Puoi leggere la skill [prima](examples/appointment-no-shows/before/SKILL.md) e [dopo](examples/appointment-no-shows/after/SKILL.md), e [la tabella intera](examples/appointment-no-shows/after/references/evidence.md). Sono in inglese.

## Che cosa ho misurato

### La stessa skill, con e senza Says Who

Ho dato la skill sugli appuntamenti mancati allo stesso modello, Claude Opus 5.6, in due chat nuove che potevano usare il web. In una ho chiesto di usare Says Who. Nell'altra ho chiesto semplicemente di correggere ciò che era sbagliato e di spiegarmi perché. Una terza chat ha fatto da giudice, senza sapere quale risultato fosse quale. Aveva una lista di controlli che avevo scritto prima di cominciare, e la regola sugli acconti era in quella lista, perché di quella mi ero già accorto io.

| | Richiesta semplice | Con Says Who |
|---|---|---|
| La regola che fa togliere gli acconti che funzionano | Rimasta: "i calcoli svolti sono tutti corretti" | Trovata e corretta |
| Prenotare due clienti insieme negli appuntamenti da 20 minuti | Rimasto, e scritto più chiaramente | Corretto, ma una frase più su dice ancora di non farlo mai |
| Verdetti sostenuti da una fonte o da un calcolo (alla richiesta semplice non li avevo chiesti) | 0 | 11 su 21 |
| Altre mancanze e contraddizioni interne, come l'acconto chiesto a chi si sente dire che "la prima volta offriamo noi" | 4 sistemate | Nessuna |
| Affermazioni nuove senza una prova | 0 | 1 |
| Errori rimasti alla fine | 7 | 8 |
| Ricerche fatte e pagine aperte | 0 | 34 |
| Tempo | 1 minuto | 4 minuti |

Il giudice ha preferito il risultato con Says Who per le prime due righe, che erano due errori seri. Ma non ha vinto su tutto. Says Who guarda soprattutto fuori dalla skill, e dentro gli sono sfuggite quattro cose che la richiesta semplice ha sistemato. Una quinta è sfuggita a tutti e due. Anche la correzione sugli acconti ha un punto debole: affida la decisione a un conteggio che dipende molto dal caso, e non lo dice. E sulle penali la skill migliorata cita solo lo studio in cui non sono servite. Il giudice consiglia di unire i due risultati, e lo consiglio anch'io: **chiedi anche una revisione normale.**

Il giudice ha provato anche a riaprire cinque delle fonti. Quattro dicevano ciò che la tabella riporta, la quinta non si è aperta.

Sull'effetto dei promemoria, la richiesta semplice ha risposto che il dato "corrisponde a ciò che so delle ricerche, ma non l'ho controllato". Says Who nasce per evitare risposte come questa.

[Le risposte delle due chat, il rapporto completo del giudice e la lista dei controlli](examples/appointment-no-shows/comparison) sono nell'esempio, come sono usciti, in inglese.

### Le prove precedenti, su altre skill

Prima avevo provato il metodo su altre cinque skill. Nella mia per gli annunci di Amazon, dove conoscevo già 11 regole sbagliate, ne ha corrette 9; senza il metodo, 6. In quattro scritte apposta, una delle quali giudicata da me, è finita in parità o quasi: un modello potente molti errori li trova già da solo. Ogni prova è stata fatta una volta sola per versione, e una differenza come 9 contro 6 capita circa una volta su tre anche fra due versioni che valgono uguale. Quanto aggiunge il metodo, quindi, non te lo so dire. Quello che ti resta in mano, ogni volta, è una tabella che puoi controllare.

I file di queste prove non sono nel repository, e nemmeno quelli delle due storie iniziali: lì hai solo la mia parola. Ho fatto tutto con Claude Code. Con Codex e OpenCode ho verificato che la skill, una volta installata, venga trovata, non quanto lavori bene.

## Come si installa e si prova

**Se non usi il terminale.**

1. Nella [pagina principale del progetto](https://github.com/danilolapegna/says-who) premi il pulsante verde *Code*, poi *Download ZIP*.
2. Estrai il file: sul Mac con un doppio clic, su Windows con il tasto destro e *Estrai tutto*. Ottieni una cartella che si chiama `says-who-main`. Se dentro ne trovi un'altra con lo stesso nome, è quella che ti serve.
3. Apri il tuo agente sulla cartella di un progetto. Quasi tutti ti chiedono di scegliere una cartella quando inizi una chat nuova, e per provare ne basta una vuota.
4. Scrivi questo, indicando il posto in cui hai messo la cartella:

> In Download c'è una cartella che si chiama says-who-main. Installa in questo progetto la skill skills/says-who. Poi installa anche examples/appointment-no-shows/before, con il nome appointment-no-shows.

La seconda skill è quella dell'esempio, così hai qualcosa su cui provare. Se ne hai una tua, puoi farne a meno. Per vedere se ha funzionato, apri una chat nuova nella stessa cartella e chiedi "quali skill hai in questo progetto?".

**Se usi il terminale.** Queste righe valgono per Claude Code, dalla cartella del tuo progetto, e richiedono Git. L'ultima porta dentro la skill dell'esempio: se ne hai una tua, puoi saltarla.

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

Quando hai visto che la skill funziona, puoi cancellare la cartella scaricata: `says-who-main`, oppure, se hai usato il terminale, la cartella `says-who` che sta direttamente nel tuo progetto. Lascia la copia che si trova fra le skill del tuo agente.

**Poi** apri una chat nuova in quel progetto e chiedi:

> Usa says-who sulla mia skill appointment-no-shows.

**Che cosa serve.** L'accesso al web per cercare le fonti e Python 3, che è gratuito, per far girare il piccolo programma. Senza web la skill fa comunque i calcoli e segna il resto come "non controllato". Senza Python, quella parte l'agente la fa a mano. Le istruzioni sono in inglese, ma l'agente ti risponde nella lingua in cui gli scrivi.

**Che cosa succede alla tua skill.** Says Who la modifica direttamente. Se la cartella è gestita con Git, un programma che conserva le versioni dei file che gli fai salvare, e lì è tutto salvato, per annullare le modifiche può affidarsi a quello. Altrimenti l'agente ha l'istruzione di conservare una copia dell'originale e di dirti dov'è. Se a quella skill tieni, copiane tu la cartella prima di cominciare.

**Quanto costa.** Gli agenti contano ciò che leggono e scrivono in *token*, cioè pezzi di parole, e il tuo abbonamento o la tua spesa dipendono da quanti ne usi. L'esempio ne ha consumati circa 94.000, contro i 22.000 della richiesta semplice, senza contare il testo riletto a ogni passaggio, che costa molto meno. Per chi paga a consumo sono circa 1,30 dollari contro 0,30, tutto compreso. Con un abbonamento non paghi niente in più, finché resti nei suoi limiti. Una skill più lunga costa di più, quindi conviene usarla sulle skill che decidono qualcosa, non su una che rinomina dei file.

## I limiti

- **Riduce le regole senza fondamento, non certifica una skill.** Una fonte può essere sbagliata, vecchia o riguardare un caso diverso dal tuo, e l'agente può leggerla male. La tabella serve a questo: apri i collegamenti delle regole a cui tieni.
- **Il programma controlla che la prova ci sia, non che sia vera.**
- **Può introdurre a sua volta affermazioni senza fonte.** Nella skill degli annunci su Amazon ne ha aggiunte quattro, contro le due della versione senza il metodo.
- **Per molte regole non esistono dati solidi.** In questi casi la risposta onesta è "è un'ipotesi, ed ecco come verificarla", e la regola resta.
- **Avere regole giuste non basta.** Secondo uno studio, le skill aiutano soprattutto perché danno un buon procedimento, e solo di rado perché aggiungono conoscenze ([Demystifying Agent Skills, 2026](https://arxiv.org/abs/2608.14036)). Per scoprire se la tua fa davvero il suo lavoro c'è una breve guida in inglese, [Testing a skill](skills/says-who/references/testing-a-skill.md). Spiega come verificare tre cose: che si apra quando deve, che trovi un errore messo apposta e che senza di lei il risultato sia peggiore.
- **Per legge, salute e denaro, una tabella non sostituisce un professionista.** La skill indica i punti in cui ne serve uno.

## Progetti vicini

Altri strumenti affrontano problemi simili, e uno di questi potrebbe servirti di più:

- [load-bearing](https://github.com/danshapiro/skill-load-bearing) controlla le ipotesi su cui si regge un piano di programmazione, prima che venga realizzato.
- [skill-writer](https://github.com/getsentry/skills), di Sentry, raccoglie le fonti mentre scrivi una skill nuova.
- [Touchstone](https://github.com/devdacian/touchstone) migliora le skill con revisioni ripetute, affidate a modelli diversi.
- [skill-creator](https://github.com/anthropics/skills), di Anthropic, ti aiuta a scrivere una skill e a confrontarne le versioni. Se non ne hai ancora nessuna, è un buon punto di partenza. Le skill che in SkillsBench peggioravano i risultati, però, erano scritte proprio con questa: controlla ciò che ne esce.

## Licenza

MIT · Danilo Lapegna
