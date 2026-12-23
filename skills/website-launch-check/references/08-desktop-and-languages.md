## 8. Also raised: desktop apps and languages

*Applies to desktop (Electron) apps and to sites or apps in more than one language.*

### 8.1 AI-written desktop (Electron) apps

- [ ] #884 **Safety walls switched off in AI-written Electron code** — AI assistants often create windows with Node access turned on, context isolation off, or no sandbox, so a script in the page can reach the whole computer. (~3)
- [ ] #885 **Links and shell commands run without checks** — AI code opens any link it is handed and builds terminal commands by pasting text together, which lets a web page run programs. (~2)
- [ ] #886 **Models misunderstand Electron's "preload bridge"** — AI gets wrong how the page and the app's privileged side should talk, so the code is either broken or too open. (~1)
- [ ] #887 **Signing and updates break after it "works on my Mac"** — unsigned or inconsistently signed builds lose automatic updates, make macOS ask for Keychain access after each update, or fail Apple's notarization even when local checks pass. (~3) [Source](https://electronjs.org/docs/latest/tutorial/code-signing)

### 8.2 Languages and translation

- [ ] #888 **English written straight into every component** — AI tools put the page text inside the code instead of in translation files, so adding a second language later means digging it all out. (~3)
- [ ] #889 **Dates, numbers and right-to-left languages forgotten** — formats are fixed to one country, and layouts break for Arabic or Hebrew. (~1)
- [ ] #890 **AI translations that are right but awkward** — machine translations read correctly but feel off, so native speakers still need to check them. (~1)

---
