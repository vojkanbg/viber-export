# Viber Export

Browse a Viber message-history ZIP on Windows and export conversations to HTML, Excel (.xlsx), or CSV. The app processes messages locally and works offline. Exports contain message text only. Photos and attachments are not included.

**Interface languages:** English, Serbian, and Greek.

## Screenshots / Snimci ekrana

The same fictional conversation is shown throughout. Svi snimci prikazuju isti izmišljeni razgovor.

**Conversation / Razgovor** — Select a row to read the full message below the table. Izaberi red da pročitaš celu poruku ispod tabele.

![Conversation window with a selected message and its full text below / Razgovor sa izabranom porukom](docs/screenshots/conversation.png)

**Statistics / Statistika** — Message counts by sender and weekly activity. Broj poruka po pošiljaocu i po nedeljama.

![Sender counts and weekly activity chart / Broj poruka po pošiljaocu i nedeljni grafikon](docs/screenshots/statistics.png)

**HTML export / HTML izvoz** — The exported file opens in a browser with the chart and message table on one page. Izvezeni fajl prikazuje grafikon i tabelu poruka na istoj strani u pregledaču.

![Offline HTML report with statistics and messages / Lokalni HTML izveštaj sa statistikom i porukama](docs/screenshots/html-export.png)

## Getting started

1. Download and extract the repository ZIP. If Python 3.10 or later is already installed, try **_Start.cmd**. If the language selection window opens, continue to step 2.
   - **Download Python:** Open the [official Python downloads for Windows](https://www.python.org/downloads/windows/). Under a stable **Python 3.13.x** release, choose **Windows installer (64-bit)** for a typical Intel or AMD PC.
   - **Install:** Open the downloaded `.exe`. On the first screen, **Install Now** includes Tcl/Tk by default. Tcl/Tk is the part of Python that displays the app’s windows.
   - **To check the setting yourself:** On the first screen choose **Customize installation**. On the next screen, **Optional Features**, make sure **tcl/tk and IDLE** is checked. Click **Next**, then **Install**. If this version is already installed, reopen the same installer and choose **Modify** to reach that checkbox.
2. Double-click **_Start.cmd** and choose your language.
3. If you already have your message-history ZIP, click **Open phone ZIP**. Otherwise, follow the five steps on the home screen. The history-export option is available only on some mobile Viber versions.
4. Double-click a conversation to search, sort, copy, or wrap messages. Open **Statistics** to see message counts by sender and activity by day, week, or month.
5. Choose **Export to HTML (recommended)** for a standalone, offline report with a chart and sortable messages. You can include or skip empty messages and “Photo message” placeholders. CSV and XLSX export the rows currently shown in the conversation.

If you find the app useful, you can [support its development via PayPal](https://www.paypal.com/paypalme/VojkanCvijanovic).

---

## Srpski

Viber Export je Windows aplikacija za pregled poruka iz Viber ZIP arhive i izvoz razgovora u HTML, Excel (.xlsx) ili CSV. Poruke se obrađuju na računaru. Aplikacija radi bez interneta. Izvoz sadrži tekst poruka. Slike i fajlovi nisu uključeni.

**Jezici interfejsa:** srpski, engleski i grčki.

### Snimci ekrana

Sva tri snimka prikazuju isti izmišljeni razgovor.

**Pregled razgovora.** Kada izabereš poruku u tabeli, njen ceo tekst se prikazuje ispod.

![Tabela poruka sa izabranom porukom i njenim punim tekstom ispod tabele](docs/screenshots/conversation.png)

**Statistika.** Tabela prikazuje koliko je poruka poslao svaki učesnik, a grafikon koliko je poruka razmenjeno svake nedelje.

![Broj poruka po učesniku i grafikon nedeljne aktivnosti](docs/screenshots/statistics.png)

**HTML izvoz.** Sačuvani razgovor možeš da otvoriš u pregledaču i bez interneta. Statistika, grafikon i poruke prikazani su na jednoj strani.

![HTML izveštaj otvoren u pregledaču sa statistikom, grafikonom i tabelom poruka](docs/screenshots/html-export.png)

### Kako se koristi

1. Preuzmi i raspakuj ZIP sa programom. Ako već imaš Python 3.10 ili noviji, pokreni **_Start.cmd**. Ako se otvori prozor za izbor jezika, instalacija je u redu i možeš odmah da izabereš jezik.
   - **Preuzmi Python:** Otvori [zvaničnu stranicu za preuzimanje Pythona za Windows](https://www.python.org/downloads/windows/). Pronađi stabilno izdanje **Python 3.13.x** i, ako koristiš uobičajen računar sa Intel ili AMD procesorom, klikni na **Windows installer (64-bit)**.
   - **Pokreni instalaciju:** Dvaput klikni na preuzeti `.exe` fajl. Na prvom ekranu možeš odmah da klikneš **Install Now**. Tcl/Tk, deo Pythona koji prikazuje prozore aplikacije, već je uključen u standardnu instalaciju.
   - **Ako želiš da proveriš kvačicu:** Na prvom ekranu izaberi **Customize installation**. Na sledećem ekranu, **Optional Features**, proveri da je označeno **tcl/tk and IDLE**. Klikni **Next**, pa **Install**. Ako je ta verzija Pythona već instalirana, ponovo pokreni isti instalacioni fajl i klikni **Modify** da dođeš do iste kvačice.
2. Pokreni **_Start.cmd** i izaberi jezik.
3. Ako već imaš ZIP sa porukama, klikni **Otvori ZIP sa telefona**. Ako ga nemaš, prati pet koraka na početnom ekranu. Dostupnost izvoza istorije zavisi od verzije Vibera na telefonu.
4. Dvaput klikni na razgovor. Poruke možeš da pretražuješ, sortiraš, kopiraš ili prelomiš u više redova. Kartica **Statistika** prikazuje broj poruka po pošiljaocu i aktivnost po danima, nedeljama ili mesecima.
5. Izaberi **Izvezi u HTML (preporučeno)** za izveštaj sa grafikonom i tabelom koji možeš da otvoriš bez interneta. Sam biraš da li uključuješ prazne poruke i oznake „Photo message“. CSV i XLSX čuvaju redove trenutno prikazane u razgovoru.

Ako ti program koristi, možeš [podržati razvoj donacijom preko PayPala](https://www.paypal.com/paypalme/VojkanCvijanovic).

### Tests / Testovi

Run / Pokreni: `python -m unittest -v`. Tests use synthetic conversations and open temporary Windows interface windows / Testovi koriste izmišljene razgovore i otvaraju probne prozore aplikacije.
