# Viber Export

Browse a Viber message-history ZIP on Windows and export conversations to HTML, Excel (.xlsx), or CSV. The app processes messages locally and works offline. Exports contain message text only. Photos and attachments are not included.

**Interface languages:** English, Serbian, and Greek.

## Screenshots / Snimci ekrana

These screenshots show version 1.22 with fictional data.

### Language selection

![Language selection](docs/screenshots/language.png)

Choose Serbian, English, or Greek to open the application in that language.

### Home screen

![Home screen](docs/screenshots/home.png)

Follow the five steps to get a message-history ZIP, or open one you have already downloaded.

### Conversation list

![Conversation list](docs/screenshots/chats.png)

After opening the ZIP, double-click a conversation to read its messages.

### Messages

![Messages](docs/screenshots/conversation.png)

Select a row to read the full message below the table.

### Statistics

![Statistics](docs/screenshots/statistics.png)

The table shows each sender’s annual and overall totals, while the chart below shows messages exchanged per month.

### HTML export options

![HTML export options](docs/screenshots/html-options.png)

Before saving, choose whether to include empty messages and “Photo message” placeholders.

### Exported HTML in a browser

![Exported HTML in a browser](docs/screenshots/html-export.png)

Open the saved HTML offline to explore sender totals, activity over time, and the message table on one page.

## Getting started

1. Download and extract the repository ZIP. If Python 3.10 or later is already installed, try **_Start.cmd**. If the language selection window opens, continue to step 2.
   - **Download Python:** Open the [official Python downloads for Windows](https://www.python.org/downloads/windows/). Under a stable **Python 3.13.x** release, choose **Windows installer (64-bit)** for a typical Intel or AMD PC.
   - **Install:** Open the downloaded `.exe`. On the first screen, **Install Now** includes Tcl/Tk by default. Tcl/Tk is the part of Python that displays the app’s windows.
   - **To check the setting yourself:** On the first screen choose **Customize installation**. On the next screen, **Optional Features**, make sure **tcl/tk and IDLE** is checked. Click **Next**, then **Install**. If this version is already installed, reopen the same installer and choose **Modify** to reach that checkbox.
2. Double-click **_Start.cmd** and choose your language.
3. If you already have your message-history ZIP, click **Open phone ZIP**. Otherwise, follow the five steps on the home screen. The history-export option is available only on some mobile Viber versions.
4. Double-click a conversation to search, sort, copy, or wrap messages. Open **Statistics** to see message counts by sender, annual and overall totals, and activity by day, week, or month.
5. Choose **Export to HTML (recommended)** for a standalone, offline report with a chart and sortable messages. You can include or skip empty messages and “Photo message” placeholders. CSV and XLSX export the rows currently shown in the conversation.

If you find the app useful, you can [support its development via PayPal](https://www.paypal.com/paypalme/VojkanCvijanovic).

---

## Srpski

Viber Export je Windows aplikacija za pregled poruka iz Viber ZIP arhive i izvoz razgovora u HTML, Excel (.xlsx) ili CSV. Poruke se obrađuju na računaru. Aplikacija radi bez interneta. Izvoz sadrži tekst poruka. Slike i fajlovi nisu uključeni.

**Jezici interfejsa:** srpski, engleski i grčki.

### Snimci ekrana

Snimci prikazuju verziju 1.22 sa izmišljenim podacima.

#### Izbor jezika

![Izbor jezika](docs/screenshots/language.png)

Klikom na dugme Srpski, English ili Ελληνικά otvaraš aplikaciju na izabranom jeziku.

#### Početni ekran

![Početni ekran](docs/screenshots/sr-home.png)

Prati pet koraka za preuzimanje ZIP arhive ili odmah otvori ZIP koji već imaš na računaru.

#### Lista razgovora

![Lista razgovora](docs/screenshots/sr-chats.png)

Kada otvoriš ZIP, dvaput klikni na razgovor čije poruke želiš da pročitaš.

#### Poruke

![Poruke](docs/screenshots/sr-conversation.png)

Izaberi red u tabeli da ispod nje pročitaš ceo tekst poruke.

#### Statistika

![Statistika](docs/screenshots/sr-statistics.png)

Tabela pokazuje koliko je poruka svako poslao ukupno i po godinama, a grafikon ispod nje prikazuje broj razmenjenih poruka po mesecima.

#### Opcije HTML izvoza

![Opcije HTML izvoza](docs/screenshots/sr-html-options.png)

Pre čuvanja izaberi da li želiš da uključiš prazne poruke i oznake „Photo message“.

#### HTML izveštaj otvoren u pregledaču

![HTML izveštaj otvoren u pregledaču](docs/screenshots/sr-html-export.png)

Sačuvani HTML otvori u pregledaču da na jednoj stranici vidiš zbir po pošiljaocu, grafikon i tabelu poruka.

### Kako se koristi

1. Preuzmi i raspakuj ZIP sa programom. Ako već imaš Python 3.10 ili noviji, pokreni **_Start.cmd**. Ako se otvori prozor za izbor jezika, instalacija je u redu i možeš odmah da izabereš jezik.
   - **Preuzmi Python:** Otvori [zvaničnu stranicu za preuzimanje Pythona za Windows](https://www.python.org/downloads/windows/). Pronađi stabilno izdanje **Python 3.13.x** i, ako koristiš uobičajen računar sa Intel ili AMD procesorom, klikni na **Windows installer (64-bit)**.
   - **Pokreni instalaciju:** Dvaput klikni na preuzeti `.exe` fajl. Na prvom ekranu možeš odmah da klikneš **Install Now**. Tcl/Tk, deo Pythona koji prikazuje prozore aplikacije, već je uključen u standardnu instalaciju.
   - **Ako želiš da proveriš kvačicu:** Na prvom ekranu izaberi **Customize installation**. Na sledećem ekranu, **Optional Features**, proveri da je označeno **tcl/tk and IDLE**. Klikni **Next**, pa **Install**. Ako je ta verzija Pythona već instalirana, ponovo pokreni isti instalacioni fajl i klikni **Modify** da dođeš do iste kvačice.
2. Pokreni **_Start.cmd** i izaberi jezik.
3. Ako već imaš ZIP sa porukama, klikni **Otvori ZIP sa telefona**. Ako ga nemaš, prati pet koraka na početnom ekranu. Dostupnost izvoza istorije zavisi od verzije Vibera na telefonu.
4. Dvaput klikni na razgovor. Poruke možeš da pretražuješ, sortiraš, kopiraš ili prelomiš u više redova. Kartica **Statistika** prikazuje broj poruka po pošiljaocu, godišnje i ukupne zbirove i aktivnost po danima, nedeljama ili mesecima.
5. Izaberi **Izvezi u HTML (preporučeno)** za izveštaj sa grafikonom i tabelom koji možeš da otvoriš bez interneta. Sam biraš da li uključuješ prazne poruke i oznake „Photo message“. CSV i XLSX čuvaju redove trenutno prikazane u razgovoru.

Ako ti program koristi, možeš [podržati razvoj donacijom preko PayPala](https://www.paypal.com/paypalme/VojkanCvijanovic).

### Tests / Testovi

Run / Pokreni: `python -m unittest -v`. Tests use synthetic conversations and open temporary Windows interface windows / Testovi koriste izmišljene razgovore i otvaraju probne prozore aplikacije.
