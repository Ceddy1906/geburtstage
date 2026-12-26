/* Geburtstage – holiday greetings, signatures and AI suggestions (mixed into the panel) */

const TEXTS = {
  de: {
    tab_holidays: "Feiertage",
    sub_occasions: "Anlässe",
    sub_recipients: "Empfänger",
    voice: "Ich- oder Wir-Form",
    voice_auto: "Automatisch",
    voice_ich: "Ich-Form",
    voice_wir: "Wir-Form",
    voice_sig: "keine Vorgabe",
    voice_default: "Ich- oder Wir-Form, wenn nichts anderes gewählt ist",
    voice_hint: "{ich wünsche|wir wünschen} = links die Ich-Form, rechts die Wir-Form.",
    h_import_all: "Alle übernehmen",
    h_own_title: "Eigene Texte für diesen Empfänger (optional)",
    h_own_hint: "Je Anlass, ein Text pro Zeile. Leer = die Texte des Anlasses. Ich-/Wir-Form: {ich wünsche|wir wünschen}",
    h_own_mark: "eigener Text",
    h_own_list: "Eigene Texte: {names}",
    h_occasions: "Anlässe",
    h_occasions_hint: "Jeder Anlass wird jährlich an die ausgewählten Empfänger gesendet. Ein Kanal bekommt pro Anlass nur eine Nachricht.",
    h_add_occasion: "Eigenen Anlass hinzufügen",
    h_occasion: "Anlass",
    h_new_occasion: "Neuer Anlass",
    h_name: "Name des Anlasses",
    h_date: "Datum (jedes Jahr)",
    h_enabled: "Aktiv – an diesem Tag automatisch senden",
    h_on: "aktiv",
    h_off: "aus",
    h_count: "{n} Empfänger",
    h_time: "Uhrzeit (ab)",
    h_time_end: "Zeitfenster bis (optional)",
    h_time_hint: "Leer = Uhrzeit aus den Einstellungen. Mit „bis“ bekommt jeder Empfänger eine zufällige Zeit im Fenster.",
    h_past_hint: "Ist der Zeitpunkt heute schon vorbei, wird beim Speichern nichts nachgeschickt.",
    h_title: "Titel der Nachricht",
    h_recipients_sel: "Empfänger dieses Anlasses",
    h_all: "Alle",
    h_none_sel: "Keine",
    h_no_recipients: "Noch keine Empfänger angelegt. Lege sie zuerst im Bereich „Empfänger“ an.",
    h_enabled_empty: "Aktiv, aber ohne Empfänger – es wird nichts gesendet.",
    h_texts_personal: "Texte – persönlich (du)",
    h_texts_formal: "Texte – förmlich (Sie)",
    h_texts_group: "Texte – Gruppe (ihr)",
    h_placeholders: "Platzhalter: {gruss} {name} {nachname} {vollername} {anlass} {jahr} {neues_jahr} {datum} {unterschrift}. Ich-/Wir-Form: {ich wünsche|wir wünschen}",
    h_preview: "Vorschau",
    h_preview_head: "Am {date} ab {time} Uhr:",
    h_preview_dup: "Wird übersprungen: Dieser Kanal bekommt schon eine Nachricht.",
    h_preview_none: "Keine Empfänger ausgewählt.",
    h_delete_occasion: "Anlass „{name}“ wirklich löschen?",
    h_recipients: "Empfänger",
    h_recipients_hint: "Eine Person oder eine Gruppe mit dem Kanal, über den sie den Gruß bekommt.",
    h_add_recipient: "Empfänger hinzufügen",
    h_from_persons: "Aus Personen übernehmen",
    h_recipient: "Empfänger",
    h_new_recipient: "Neuer Empfänger",
    h_first_name: "Vorname (oder Name der Gruppe)",
    h_channel: "Kanal",
    h_style: "Anredeform",
    h_style_personal: "Persönlich (du)",
    h_style_formal: "Förmlich (Sie)",
    h_style_group: "Gruppe (ihr)",
    h_greeting_line: "Eigene Begrüßung (optional)",
    h_greeting_line_hint: "Ersetzt {gruss}, z. B. „Hallo Familie“. Leer = passend zu Anrede und Name, bei Gruppen „Hallo ihr Lieben“.",
    h_prefill: "Aus Person übernehmen",
    h_delete_recipient: "Empfänger „{name}“ wirklich löschen?",
    h_empty_recipients: "Noch keine Empfänger.",
    h_import_hint: "Nutzen mehrere Personen denselben Kanal, wird daraus eine Gruppe. Bereits vorhandene Kanäle werden nicht angeboten.",
    h_import_none: "Alle Kanäle deiner Personen sind schon als Empfänger angelegt.",
    h_import_run: "Übernehmen",
    h_group_of: "Gruppe aus {names}",
    err_name: "Bitte gib dem Anlass einen Namen.",
    err_first: "Bitte trage einen Vornamen oder Gruppennamen ein.",
    err_target: "Bitte wähle einen Kanal aus.",
    err_date: "Bitte wähle ein gültiges Datum.",
    sig: "Unterschrift",
    sig_default: "Standard ({text})",
    sig_default_none: "Standard (keine)",
    sig_none: "Ohne Unterschrift",
    sig_title: "Unterschriften",
    sig_hint: "Wird unter Gratulationen und Feiertagsgrüße gesetzt, z. B. „Liebe Grüße, Alex“. Pro Person oder Empfänger wählbar.",
    sig_add: "Unterschrift hinzufügen",
    sig_standard: "Standard-Unterschrift",
    ai_title: "KI für Textvorschläge",
    ai_entity: "KI-Aufgabe aus Home Assistant",
    ai_missing: "In Home Assistant ist keine KI-Aufgabe (ai_task) eingerichtet. Textvorschläge sind deshalb nicht verfügbar.",
    ai_wishes: "Wünsche an die KI (optional), z. B. „locker, mit etwas Humor, wir-Form“",
    ai_run: "Mit KI erzeugen",
    ai_busy: "KI schreibt …",
    ai_done: "Vorschläge eingefügt – bitte prüfen und speichern.",
    ai_failed: "Die KI konnte keine Texte liefern: {error}",
    ai_privacy: "An den KI-Anbieter ({ai}) gehen nur Anlass, Anredeform und deine Eingabe in diesem Feld. Namen, Geburtsdaten und Kanäle werden nicht übertragen. Schreib hier nichts hinein, was der Anbieter nicht sehen soll. Die Vorschläge ersetzen die Texte im Feld erst, wenn du speicherst.",
    own_texts: "Eigene Texte für diese Person (optional)",
    own_note: "Notiz für die KI, z. B. „segelt gern, liebt Kuchen“",
    own_hint: "Ein Text pro Zeile. Leer = die allgemeinen Gratulationstexte. Ich-/Wir-Form: {ich wünsche|wir wünschen}",
  },
  en: {
    tab_holidays: "Holidays",
    sub_occasions: "Occasions",
    sub_recipients: "Recipients",
    voice: "I or we",
    voice_auto: "Automatic",
    voice_ich: "I",
    voice_wir: "We",
    voice_sig: "not set",
    voice_default: "I or we, if nothing else is chosen",
    voice_hint: "{I wish|we wish} = left for one sender, right for several.",
    h_import_all: "Add all",
    h_own_title: "Own texts for this recipient (optional)",
    h_own_hint: "Per occasion, one text per line. Empty = the texts of the occasion. I/we: {I wish|we wish}",
    h_own_mark: "own text",
    h_own_list: "Own texts: {names}",
    h_occasions: "Occasions",
    h_occasions_hint: "Every occasion is sent once a year to the selected recipients. A channel only gets one message per occasion.",
    h_add_occasion: "Add own occasion",
    h_occasion: "Occasion",
    h_new_occasion: "New occasion",
    h_name: "Name of the occasion",
    h_date: "Date (every year)",
    h_enabled: "Active – send automatically on this day",
    h_on: "active",
    h_off: "off",
    h_count: "{n} recipients",
    h_time: "Time (from)",
    h_time_end: "Time window until (optional)",
    h_time_hint: "Empty = time from the settings. With “until” every recipient gets a random time in the window.",
    h_past_hint: "If today's time has already passed, saving does not send anything afterwards.",
    h_title: "Message title",
    h_recipients_sel: "Recipients of this occasion",
    h_all: "All",
    h_none_sel: "None",
    h_no_recipients: "No recipients yet. Add them in the “Recipients” section first.",
    h_enabled_empty: "Active but without recipients – nothing will be sent.",
    h_texts_personal: "Texts – personal",
    h_texts_formal: "Texts – formal",
    h_texts_group: "Texts – group",
    h_placeholders: "Placeholders: {greeting} {first_name} {last_name} {full_name} {occasion} {year} {new_year} {date} {signature}. I/we: {I wish|we wish}",
    h_preview: "Preview",
    h_preview_head: "On {date} from {time}:",
    h_preview_dup: "Skipped: this channel already gets a message.",
    h_preview_none: "No recipients selected.",
    h_delete_occasion: "Really delete the occasion “{name}”?",
    h_recipients: "Recipients",
    h_recipients_hint: "A person or a group together with the channel that receives the greeting.",
    h_add_recipient: "Add recipient",
    h_from_persons: "Take from people",
    h_recipient: "Recipient",
    h_new_recipient: "New recipient",
    h_first_name: "First name (or name of the group)",
    h_channel: "Channel",
    h_style: "Form of address",
    h_style_personal: "Personal",
    h_style_formal: "Formal",
    h_style_group: "Group",
    h_greeting_line: "Own greeting line (optional)",
    h_greeting_line_hint: "Replaces {greeting}, e.g. “Hello family”. Empty = built from salutation and name, “Hello everyone” for groups.",
    h_prefill: "Take from a person",
    h_delete_recipient: "Really delete the recipient “{name}”?",
    h_empty_recipients: "No recipients yet.",
    h_import_hint: "If several people share a channel they become one group. Channels that exist already are not offered.",
    h_import_none: "All channels of your people are recipients already.",
    h_import_run: "Add",
    h_group_of: "Group of {names}",
    err_name: "Please give the occasion a name.",
    err_first: "Please enter a first name or group name.",
    err_target: "Please choose a channel.",
    err_date: "Please choose a valid date.",
    sig: "Signature",
    sig_default: "Default ({text})",
    sig_default_none: "Default (none)",
    sig_none: "No signature",
    sig_title: "Signatures",
    sig_hint: "Added below birthday and holiday greetings, e.g. “Best wishes, Alex”. Selectable per person or recipient.",
    sig_add: "Add signature",
    sig_standard: "Default signature",
    ai_title: "AI for text suggestions",
    ai_entity: "AI task from Home Assistant",
    ai_missing: "No AI task (ai_task) is set up in Home Assistant, so text suggestions are not available.",
    ai_wishes: "Wishes for the AI (optional), e.g. “relaxed, a bit of humour, written as we”",
    ai_run: "Generate with AI",
    ai_busy: "The AI is writing …",
    ai_done: "Suggestions inserted – please check and save.",
    ai_failed: "The AI could not deliver texts: {error}",
    ai_privacy: "Only the occasion, the form of address and what you type here are sent to the AI provider ({ai}). Names, birth dates and channels are not transmitted. Do not enter anything the provider should not see. The suggestions only replace the texts once you save.",
    own_texts: "Own texts for this person (optional)",
    own_note: "Note for the AI, e.g. “likes sailing and cake”",
    own_hint: "One text per line. Empty = the general greeting texts. I/we: {I wish|we wish}",
  },
};

const STYLES = ["personal", "formal", "group"];

export function installHolidays(Panel, { esc, panelTexts }) {
  for (const lang of Object.keys(TEXTS)) Object.assign(panelTexts[lang], TEXTS[lang]);

  const lines = (value) => value.split("\n").map((l) => l.trim()).filter(Boolean);
  const fullName = (r) => [r.first_name, r.last_name].filter(Boolean).join(" ");

  Object.assign(Panel.prototype, {
    // ------------------------------------------------------------ signatures
    _signatureSelect(id, value) {
      const s = this._settings;
      const list = s.signatures || [];
      const def = list.find((x) => x.id === s.default_signature);
      const short = (text) => esc(text.replace(/\s+/g, " "));
      const option = (v, label) => `<option value="${esc(v)}"${(value || "") === v ? " selected" : ""}>${label}</option>`;
      return `<select id="${id}">
        ${option("", def ? esc(this.t("sig_default", { text: def.text.replace(/\s+/g, " ") })) : esc(this.t("sig_default_none")))}
        ${option("none", esc(this.t("sig_none")))}
        ${list.map((x) => option(x.id, short(x.text))).join("")}
      </select>`;
    },

    _voiceName(value) {
      return this.t(value === "wir" ? "voice_wir" : "voice_ich");
    },

    /** "Automatic" follows the chosen signature, otherwise the general setting. */
    _voiceSelect(id, value) {
      const option = (v, label) => `<option value="${v}"${(value || "") === v ? " selected" : ""}>${esc(label)}</option>`;
      return `<select id="${id}">${option("", this.t("voice_auto"))}
        ${option("ich", this.t("voice_ich"))}${option("wir", this.t("voice_wir"))}</select>`;
    },

    _signatureLabel(value) {
      if (value === "none") return this.t("sig_none");
      const list = this._settings.signatures || [];
      const hit = list.find((x) => x.id === value) || list.find((x) => x.id === this._settings.default_signature);
      return hit ? hit.text.replace(/\s+/g, " ") : this.t("none");
    },

    _extrasCard() {
      const s = this._settings;
      const ai = this._aiEntities.length
        ? `<div class="field"><label>${esc(this.t("ai_entity"))}</label><select id="x_ai">${this._aiEntities
            .map((e) => `<option value="${esc(e.value)}"${s.ai_entity === e.value ? " selected" : ""}>${esc(e.label)}</option>`)
            .join("")}</select></div>`
        : `<div class="hint">${esc(this.t("ai_missing"))}</div>`;
      return `<div class="card">
        <h2>${esc(this.t("voice"))}</h2>
        <div class="field"><label>${esc(this.t("voice_default"))}</label><select id="x_voice">
          <option value="ich"${s.default_voice !== "wir" ? " selected" : ""}>${esc(this.t("voice_ich"))}</option>
          <option value="wir"${s.default_voice === "wir" ? " selected" : ""}>${esc(this.t("voice_wir"))}</option></select></div>
        <div class="hint">${esc(this.t("voice_hint"))}</div>
      </div>
      <div class="card">
        <h2>${esc(this.t("sig_title"))}</h2>
        <div class="hint" style="margin:-6px 0 12px">${esc(this.t("sig_hint"))}</div>
        <div id="x_sigs"></div>
        <button type="button" class="btn" id="x_sig_add"><ha-icon icon="mdi:plus"></ha-icon>${esc(this.t("sig_add"))}</button>
      </div>
      <div class="card"><h2>${esc(this.t("ai_title"))}</h2>${ai}</div>`;
    },

    _renderSignatures(extra = false) {
      const box = this.shadowRoot.querySelector("#x_sigs");
      if (!box) return;
      const s = this._settings;
      const list = [...(s.signatures || []), ...(extra ? [{ id: "", text: "" }] : [])];
      box.innerHTML = list
        .map(
          (x) => `<div class="sig-row" data-id="${esc(x.id)}">
            <textarea class="sig-text" rows="2">${esc(x.text)}</textarea>
            <select class="sig-voice">${["", "ich", "wir"]
              .map((v) => `<option value="${v}"${(x.voice || "") === v ? " selected" : ""}>${esc(this.t(v ? `voice_${v}` : "voice_sig"))}</option>`)
              .join("")}</select>
            <button type="button" class="icon sig-del" title="${esc(this.t("delete"))}"><ha-icon icon="mdi:delete"></ha-icon></button></div>`,
        )
        .join("") +
        (s.signatures?.length
          ? `<div class="field"><label>${esc(this.t("sig_standard"))}</label><select id="x_sig_def"><option value="">${esc(this.t("sig_none"))}</option>${s.signatures
              .map((x) => `<option value="${esc(x.id)}"${s.default_signature === x.id ? " selected" : ""}>${esc(x.text.replace(/\s+/g, " "))}</option>`)
              .join("")}</select></div>`
          : "");
      const collect = () =>
        [...box.querySelectorAll(".sig-row")].map((row) => ({
          id: row.dataset.id,
          text: row.querySelector(".sig-text").value.trim(),
          voice: row.querySelector(".sig-voice").value,
        }));
      const save = async (signatures) => {
        await this._autoSave({ signatures });
        this._renderSignatures();
      };
      box.querySelectorAll(".sig-text, .sig-voice").forEach((el) =>
        el.addEventListener("change", () => {
          // A new signature without text is not stored yet, so keep its row.
          if (el.closest(".sig-row").querySelector(".sig-text").value.trim()) save(collect());
        }),
      );
      box.querySelectorAll(".sig-del").forEach((el) =>
        el.addEventListener("click", () => {
          const row = el.closest(".sig-row");
          row.remove();
          save(collect());
        }),
      );
      box.querySelector("#x_sig_def")?.addEventListener("change", (ev) => this._autoSave({ default_signature: ev.target.value }));
    },

    _bindSettingsExtras(el) {
      this._renderSignatures();
      el.querySelector("#x_sig_add").addEventListener("click", () => this._renderSignatures(true));
      el.querySelector("#x_voice").addEventListener("change", (ev) => this._autoSave({ default_voice: ev.target.value }));
      el.querySelector("#x_ai")?.addEventListener("change", async (ev) => {
        await this._autoSave({ ai_entity: ev.target.value });
        // The privacy hint of the birthday texts names the chosen AI.
        this._renderBirthdayTexts();
      });
    },

    // ------------------------------------------------------------ AI
    /** Put the "generate with AI" controls above a textarea. */
    _addAi(textarea, params, wishesInput = null) {
      if (!textarea || !this._aiEntities.length) return;
      const chosen = this._aiEntities.find((e) => e.value === this._settings.ai_entity) || this._aiEntities[0];
      const box = document.createElement("div");
      box.className = "ai";
      box.innerHTML = `<div class="ai-row">${wishesInput ? "" : `<input type="text" maxlength="800" placeholder="${esc(this.t("ai_wishes"))}">`}
        <button type="button" class="btn"><ha-icon icon="mdi:creation"></ha-icon><span>${esc(this.t("ai_run"))}</span></button></div>
        <div class="hint">${esc(this.t("ai_privacy", { ai: chosen.label }))}</div>`;
      textarea.before(box);
      const input = wishesInput || box.querySelector("input");
      const button = box.querySelector("button");
      const label = button.querySelector("span");
      const run = async () => {
        if (button.disabled) return;
        button.disabled = true;
        label.textContent = this.t("ai_busy");
        try {
          const res = await this._hass.callWS({ type: "geburtstage/ai_generate", wishes: input.value.trim(), ...params() });
          textarea.value = res.texts.join("\n");
          this._toast(this.t("ai_done"));
        } catch (err) {
          this._dialogError(textarea, this.t("ai_failed", { error: err.message || err }));
        } finally {
          button.disabled = false;
          label.textContent = this.t("ai_run");
        }
      };
      button.addEventListener("click", run);
      // Enter in the wishes field must not submit the surrounding form. A field shared by
      // several textareas does not start anything, as it is unclear which one is meant.
      input.addEventListener("keydown", (ev) => {
        if (ev.key !== "Enter") return;
        ev.preventDefault();
        if (!wishesInput) run();
      });
    },

    /** Toasts are hidden behind modal dialogs, so show errors inside the dialog. */
    _dialogError(node, message) {
      if (!node.closest("dialog")) return this._toast(message, true);
      node.parentElement.querySelector(".dlg-error")?.remove();
      const box = document.createElement("div");
      box.className = "preview dlg-error";
      box.textContent = message;
      node.before(box);
    },

    // ------------------------------------------------------------ tab
    _renderHolidays() {
      const root = this.shadowRoot;
      const el = root.getElementById("holidays");
      if (!el || !this._holidays) return;
      const { occasions, recipients } = this._holidays;
      const occRows = occasions
        .map((o) => {
          const count = o.recipient_ids.length;
          return `<tr><td><b>${esc(o.name)}</b>${o.enabled && !count ? `<div class="sub">${esc(this.t("h_enabled_empty"))}</div>` : ""}</td>
            <td>${esc(this._dayMonth(o.next_date))}<div class="sub">${esc(this._nextText(o))}</div></td>
            <td class="col-hide">${esc(this.t("h_count", { n: count }))}</td>
            <td><label class="check" style="margin:0"><input type="checkbox" class="h-toggle" data-id="${esc(o.id)}"${o.enabled ? " checked" : ""}> ${esc(this.t(o.enabled ? "h_on" : "h_off"))}</label></td>
            <td class="actions"><button class="icon" data-action="h-occasion" data-id="${esc(o.id)}" title="${esc(this.t("edit"))}"><ha-icon icon="mdi:pencil"></ha-icon></button></td></tr>`;
        })
        .join("");
      const recRows = recipients
        .map(
          (r) => `<tr><td><b>${esc(fullName(r))}</b><div class="sub">${esc(this.t(`h_style_${r.style}`))}</div>${this._ownList(r)}</td>
            <td>${esc(this._targetLabel(r.target))}</td>
            <td class="col-hide">${esc(this._signatureLabel(r.signature_id))}</td>
            <td class="actions"><button class="icon" data-action="h-recipient" data-id="${esc(r.id)}" title="${esc(this.t("edit"))}"><ha-icon icon="mdi:pencil"></ha-icon></button>
              <button class="icon" data-action="h-recipient-delete" data-id="${esc(r.id)}" title="${esc(this.t("delete"))}"><ha-icon icon="mdi:delete"></ha-icon></button></td></tr>`,
        )
        .join("");
      root.getElementById("sub-occasions").innerHTML = `
        <div class="card">
          <h2>${esc(this.t("h_occasions"))}</h2>
          <div class="hint" style="margin:-6px 0 12px">${esc(this.t("h_occasions_hint"))}</div>
          <table><tbody>${occRows}</tbody></table>
          <div class="bar" style="margin-top:12px"><button class="btn" data-action="h-occasion-add"><ha-icon icon="mdi:plus"></ha-icon>${esc(this.t("h_add_occasion"))}</button></div>
        </div>`;
      root.getElementById("sub-recipients").innerHTML = `
        <div class="card">
          <h2>${esc(this.t("h_recipients"))}</h2>
          <div class="hint" style="margin:-6px 0 12px">${esc(this.t("h_recipients_hint"))}</div>
          <div class="bar">
            <button class="btn primary" data-action="h-recipient-add"><ha-icon icon="mdi:plus"></ha-icon>${esc(this.t("h_add_recipient"))}</button>
            <button class="btn" data-action="h-recipient-import"><ha-icon icon="mdi:account-multiple-plus"></ha-icon>${esc(this.t("h_from_persons"))}</button>
          </div>
          ${recipients.length ? `<table><tbody>${recRows}</tbody></table>` : `<div class="empty">${esc(this.t("h_empty_recipients"))}</div>`}
        </div>`;
      el.querySelectorAll(".h-toggle").forEach((box) =>
        box.addEventListener("change", async () => {
          try {
            const res = await this._hass.callWS({ type: "geburtstage/occasion_upsert", occasion: { id: box.dataset.id, enabled: box.checked } });
            this._holidays = res.holidays;
            this._toast(this.t("saved"));
          } catch (err) {
            this._toast(this._errorText(err), true);
          }
          this._renderHolidays();
        }),
      );
    },

    _ownList(recipient) {
      const names = this._holidays.occasions.filter((o) => recipient.custom_texts?.[o.id]).map((o) => o.name);
      return names.length ? `<div class="sub">${esc(this.t("h_own_list", { names: names.join(", ") }))}</div>` : "";
    },

    _dayMonth(iso) {
      const locale = this._hass.locale?.language || this._hass.language || "en";
      return new Intl.DateTimeFormat(locale, { day: "2-digit", month: "2-digit" }).format(new Date(`${iso}T12:00:00`));
    },

    _holidayAction(action, id) {
      const find = (list) => list.find((x) => x.id === id);
      switch (action) {
        case "h-occasion": return this._openOccasion(find(this._holidays.occasions));
        case "h-occasion-add": return this._openOccasion(null);
        case "h-recipient": return this._openRecipient(find(this._holidays.recipients));
        case "h-recipient-add": return this._openRecipient(null);
        case "h-recipient-delete": return this._deleteRecipient(find(this._holidays.recipients));
        case "h-recipient-import": return this._openRecipientImport();
      }
    },

    _confirm(message, onYes) {
      const dlg = this.shadowRoot.getElementById("confirm");
      dlg.innerHTML = `<div class="dlg-head">${esc(this.t("delete"))}</div><div class="dlg-body">${esc(message)}</div>
        <div class="dlg-foot"><button class="btn" id="c_no">${esc(this.t("cancel"))}</button>
        <button class="btn danger" id="c_yes">${esc(this.t("delete"))}</button></div>`;
      dlg.querySelector("#c_no").addEventListener("click", () => dlg.close());
      dlg.querySelector("#c_yes").addEventListener("click", async () => {
        try {
          await onYes();
          dlg.close();
          this._renderHolidays();
          this._toast(this.t("deleted"));
        } catch (err) {
          dlg.close();
          this._toast(this._errorText(err), true);
        }
      });
      dlg.showModal();
    },

    // ------------------------------------------------------------ occasion dialog
    _openOccasion(occasion) {
      const o = occasion || {
        id: "", name: "", enabled: false, next_date: "", send_time: "", send_time_end: "", title: "", title_enabled: true,
        recipient_ids: [], texts_personal: [], texts_formal: [], texts_group: [], builtin: false,
      };
      const recipients = this._holidays.recipients;
      const dlg = this.shadowRoot.getElementById("dlg");
      const time = (v) => esc((v || "").slice(0, 5));
      dlg.innerHTML = `
        <div class="dlg-head">${esc(occasion ? o.name : this.t("h_new_occasion"))}</div>
        <form id="form" novalidate>
        <div class="dlg-body">
          <div class="row">
            <div class="field"><label>${esc(this.t("h_name"))} *</label><input id="o_name" maxlength="60" value="${esc(o.name)}"></div>
            <div class="field"><label>${esc(this.t("h_date"))} *</label><input id="o_date" type="date" value="${esc(o.next_date)}"></div>
          </div>
          <label class="check"><input id="o_enabled" type="checkbox"${o.enabled ? " checked" : ""}> ${esc(this.t("h_enabled"))}</label>
          <div class="row">
            <div class="field"><label>${esc(this.t("h_time"))}</label><input id="o_time" type="time" value="${time(o.send_time)}"></div>
            <div class="field"><label>${esc(this.t("h_time_end"))}</label><input id="o_time_end" type="time" value="${time(o.send_time_end)}"></div>
          </div>
          <div class="hint" style="margin:-8px 0 14px">${esc(this.t("h_time_hint"))} ${esc(this.t("h_past_hint"))}</div>
          <div class="field"><label>${esc(this.t("h_title"))}</label><input id="o_title" maxlength="100" value="${esc(o.title || "")}">
            <label class="check" style="margin:8px 0 0"><input id="o_title_on" type="checkbox"${o.title_enabled ? " checked" : ""}> ${esc(this.t("s_title_enabled"))}</label></div>
          <div class="field"><label>${esc(this.t("h_recipients_sel"))}</label>
            ${recipients.length
              ? `<div class="bar" style="margin-bottom:6px"><button type="button" class="btn" id="o_all">${esc(this.t("h_all"))}</button><button type="button" class="btn" id="o_none">${esc(this.t("h_none_sel"))}</button></div>
                 <div class="pick">${recipients
                   .map((r) => `<label class="check"><input type="checkbox" class="o-rec" value="${esc(r.id)}"${o.recipient_ids.includes(r.id) ? " checked" : ""}>
                     <span>${esc(fullName(r))}<div class="sub">${esc(this._targetLabel(r.target))}${r.custom_texts?.[o.id] ? ` · ${esc(this.t("h_own_mark"))}` : ""}</div></span></label>`)
                   .join("")}</div>`
              : `<div class="hint">${esc(this.t("h_no_recipients"))}</div>`}
          </div>
          ${STYLES.map((style) => `<details><summary>${esc(this.t(`h_texts_${style}`))}</summary>
              <textarea id="o_texts_${style}">${esc((o[`texts_${style}`] || []).join("\n"))}</textarea></details>`).join("")}
          <div class="hint">${esc(this.t("h_placeholders"))}</div>
          <div id="o_preview"></div>
        </div>
        <div class="dlg-foot">
          <div class="left">
            <button type="button" class="btn" id="o_b_preview">${esc(this.t("h_preview"))}</button>
            <button type="button" class="btn" id="o_b_test">${esc(this.t("send_test"))}</button>
            ${occasion && !o.builtin ? `<button type="button" class="btn danger" id="o_b_delete">${esc(this.t("delete"))}</button>` : ""}
          </div>
          <button type="button" class="btn" id="o_b_cancel">${esc(this.t("cancel"))}</button>
          <button type="submit" class="btn primary">${esc(this.t("save"))}</button>
        </div></form>`;
      const $ = (sel) => dlg.querySelector(sel);
      const read = () => {
        const date = $("#o_date").value;
        const data = {
          name: $("#o_name").value.trim(),
          month: date ? Number(date.slice(5, 7)) : 0,
          day: date ? Number(date.slice(8, 10)) : 0,
          enabled: $("#o_enabled").checked,
          send_time: $("#o_time").value,
          send_time_end: $("#o_time_end").value,
          title: $("#o_title").value.trim(),
          title_enabled: $("#o_title_on").checked,
          recipient_ids: [...dlg.querySelectorAll(".o-rec:checked")].map((x) => x.value),
        };
        for (const style of STYLES) data[`texts_${style}`] = lines($(`#o_texts_${style}`).value);
        // An emptied list means "use the defaults".
        for (const style of STYLES) if (!data[`texts_${style}`].length) data[`texts_${style}`] = null;
        if (o.id) data.id = o.id;
        return data;
      };
      for (const style of STYLES) {
        this._addAi($(`#o_texts_${style}`), () => {
          const params = { style, occasion_name: $("#o_name").value.trim() };
          if (o.id) params.occasion_id = o.id;
          return params;
        });
      }
      const all = (checked) => dlg.querySelectorAll(".o-rec").forEach((x) => { x.checked = checked; });
      $("#o_all")?.addEventListener("click", () => all(true));
      $("#o_none")?.addEventListener("click", () => all(false));
      const show = (html) => { $("#o_preview").innerHTML = html; $("#o_preview").scrollIntoView({ block: "nearest" }); };
      const fail = (err) => show(`<div class="preview dlg-error">${esc(this._errorText(err))}</div>`);
      $("#o_b_preview").addEventListener("click", async () => {
        try {
          const res = await this._hass.callWS({ type: "geburtstage/occasion_preview", occasion: read() });
          const from = res.send_time.slice(0, 5) + (res.send_time_end ? `–${res.send_time_end.slice(0, 5)}` : "");
          show(
            res.rows.length
              ? `<div class="hint">${esc(this.t("h_preview_head", { date: this._dayMonth(res.date), time: from }))}</div>` +
                  res.rows
                    .map((r) => `<div class="preview"><b>${esc(r.name)}</b> <span class="sub">→ ${esc(this._targetLabel(r.target))}</span><br>${
                      r.duplicate ? `<i>${esc(this.t("h_preview_dup"))}</i>` : esc(r.message)
                    }</div>`)
                    .join("")
              : `<div class="preview">${esc(this.t("h_preview_none"))}</div>`,
          );
        } catch (err) {
          fail(err);
        }
      });
      $("#o_b_test").addEventListener("click", async () => {
        try {
          const res = await this._hass.callWS({ type: "geburtstage/occasion_test", occasion: read() });
          show(`<div class="preview">${esc(this.t("test_sent", { target: this._targetLabel(res.notify) }))}<br>${esc(res.message)}</div>`);
        } catch (err) {
          fail(err);
        }
      });
      $("#o_b_delete")?.addEventListener("click", () => {
        dlg.close();
        this._confirm(this.t("h_delete_occasion", { name: o.name }), async () => {
          const res = await this._hass.callWS({ type: "geburtstage/occasion_delete", occasion_id: o.id });
          this._holidays = res.holidays;
        });
      });
      $("#o_b_cancel").addEventListener("click", () => dlg.close());
      $("#form").addEventListener("submit", async (ev) => {
        ev.preventDefault();
        try {
          const res = await this._hass.callWS({ type: "geburtstage/occasion_upsert", occasion: read() });
          this._holidays = res.holidays;
          dlg.close();
          this._renderHolidays();
          this._toast(this.t("saved"));
        } catch (err) {
          fail(err);
        }
      });
      dlg.showModal();
    },

    // ------------------------------------------------------------ recipients
    _openRecipient(recipient) {
      const r = recipient || { id: "", first_name: "", last_name: "", salutation: "", style: "personal", target: "", greeting_line: "", signature_id: "", voice: "", ai_note: "", custom_texts: {} };
      const own = r.custom_texts || {};
      const occasions = this._holidays.occasions;
      const dlg = this.shadowRoot.getElementById("dlg");
      const option = (value, current, label) => `<option value="${esc(value)}"${current === value ? " selected" : ""}>${esc(label)}</option>`;
      const persons = [...this._persons].sort((a, b) => a.name.localeCompare(b.name));
      dlg.innerHTML = `
        <div class="dlg-head">${esc(this.t(recipient ? "h_recipient" : "h_new_recipient"))}</div>
        <form id="form" novalidate>
        <div class="dlg-body">
          ${recipient ? "" : `<div class="field"><label>${esc(this.t("h_prefill"))}</label><select id="r_person">
              <option value="">${esc(this.t("choose"))}</option>${persons.map((p) => `<option value="${esc(p.id)}">${esc(p.name)}</option>`).join("")}</select></div>`}
          <div class="row">
            <div class="field"><label>${esc(this.t("h_first_name"))} *</label><input id="r_first" value="${esc(r.first_name)}"></div>
            <div class="field"><label>${esc(this.t("last_name"))}</label><input id="r_last" value="${esc(r.last_name)}"></div>
          </div>
          <div class="row">
            <div class="field"><label>${esc(this.t("h_style"))}</label><select id="r_style">${STYLES.map((s) => option(s, r.style, this.t(`h_style_${s}`))).join("")}</select></div>
            <div class="field"><label>${esc(this.t("salutation"))}</label><select id="r_sal">
              ${option("herr", r.salutation, this.t("sal_herr"))}${option("frau", r.salutation, this.t("sal_frau"))}${option("", r.salutation, this.t("sal_none"))}</select></div>
          </div>
          <div class="field"><label>${esc(this.t("h_channel"))} *</label>${this._comboHtml("r_target", r.target)}</div>
          <div class="field"><label>${esc(this.t("h_greeting_line"))}</label><input id="r_line" maxlength="100" value="${esc(r.greeting_line)}"><div class="hint">${esc(this.t("h_greeting_line_hint"))}</div></div>
          <div class="row">
            <div class="field"><label>${esc(this.t("sig"))}</label>${this._signatureSelect("r_sig", r.signature_id)}</div>
            <div class="field"><label>${esc(this.t("voice"))}</label>${this._voiceSelect("r_voice", r.voice)}</div>
          </div>
          <div class="field"><label>${esc(this.t("h_own_title"))}</label>
            <input id="r_note" maxlength="500" placeholder="${esc(this.t("own_note"))}" value="${esc(r.ai_note || "")}">
            <div class="hint" style="margin-bottom:8px">${esc(this.t("h_own_hint"))}</div>
            ${occasions
              .map((o) => `<details${own[o.id] ? " open" : ""}><summary>${esc(o.name)}</summary>
                <textarea class="r-text" data-id="${esc(o.id)}">${esc((own[o.id] || []).join("\n"))}</textarea></details>`)
              .join("")}
          </div>
          <div id="r_error"></div>
        </div>
        <div class="dlg-foot">
          <button type="button" class="btn" id="r_cancel">${esc(this.t("cancel"))}</button>
          <button type="submit" class="btn primary">${esc(this.t("save"))}</button>
        </div></form>`;
      const $ = (sel) => dlg.querySelector(sel);
      this._initCombo($("#r_target"));
      dlg.querySelectorAll(".r-text").forEach((area) =>
        this._addAi(area, () => ({ style: $("#r_style").value, occasion_id: area.dataset.id }), $("#r_note")),
      );
      $("#r_person")?.addEventListener("change", (ev) => {
        const p = this._persons.find((x) => x.id === ev.target.value);
        if (!p) return;
        $("#r_first").value = p.first_name;
        $("#r_last").value = p.last_name;
        $("#r_sal").value = p.salutation;
        $("#r_style").value = p.style;
        if (p.signature_id) $("#r_sig").value = p.signature_id;
        $("#r_voice").value = p.voice || "";
        $("#r_note").value = p.ai_note || "";
        if (p.greeting_notify) {
          $("#r_target").dataset.value = p.greeting_notify;
          $("#r_target input").value = this._targetDisplay(p.greeting_notify);
          $("#r_target .combo-clear").hidden = false;
        }
      });
      $("#r_cancel").addEventListener("click", () => dlg.close());
      $("#form").addEventListener("submit", async (ev) => {
        ev.preventDefault();
        const data = {
          first_name: $("#r_first").value.trim(),
          last_name: $("#r_last").value.trim(),
          style: $("#r_style").value,
          salutation: $("#r_sal").value,
          target: this._comboValue($("#r_target")),
          greeting_line: $("#r_line").value.trim(),
          signature_id: $("#r_sig").value,
          voice: $("#r_voice").value,
          ai_note: $("#r_note").value.trim(),
          custom_texts: Object.fromEntries([...dlg.querySelectorAll(".r-text")].map((a) => [a.dataset.id, lines(a.value)])),
        };
        if (r.id) data.id = r.id;
        try {
          const res = await this._hass.callWS({ type: "geburtstage/recipient_upsert", recipient: data });
          this._holidays = res.holidays;
          dlg.close();
          this._renderHolidays();
          this._toast(this.t("saved"));
        } catch (err) {
          $("#r_error").innerHTML = `<div class="preview dlg-error">${esc(this._errorText(err))}</div>`;
        }
      });
      dlg.showModal();
    },

    _deleteRecipient(recipient) {
      if (!recipient) return;
      this._confirm(this.t("h_delete_recipient", { name: fullName(recipient) }), async () => {
        const res = await this._hass.callWS({ type: "geburtstage/recipient_delete", recipient_id: recipient.id });
        this._holidays = res.holidays;
      });
    },

    /** One suggestion per channel: a single person, or a group for a shared channel. */
    _recipientSuggestions() {
      const used = new Set(this._holidays.recipients.map((r) => r.target));
      const byTarget = new Map();
      for (const p of this._persons) {
        if (!p.greeting_notify || used.has(p.greeting_notify)) continue;
        if (!byTarget.has(p.greeting_notify)) byTarget.set(p.greeting_notify, []);
        byTarget.get(p.greeting_notify).push(p);
      }
      return [...byTarget].map(([target, people]) => {
        if (people.length === 1) {
          const p = people[0];
          return {
            label: p.name,
            data: { first_name: p.first_name, last_name: p.last_name, salutation: p.salutation, style: p.style, signature_id: p.signature_id || "", voice: p.voice || "", ai_note: p.ai_note || "", target },
          };
        }
        const name = this._targetLabel(target).replace(/^.*?\(@[^)]*\)\s*/, "");
        return {
          label: name,
          detail: this.t("h_group_of", { names: people.map((p) => p.first_name).join(", ") }),
          data: { first_name: name, style: "group", target },
        };
      });
    },

    _openRecipientImport() {
      const suggestions = this._recipientSuggestions();
      const dlg = this.shadowRoot.getElementById("dlg");
      dlg.innerHTML = `<div class="dlg-head">${esc(this.t("h_from_persons"))}</div>
        <div class="dlg-body"><div class="hint" style="margin-bottom:12px">${esc(this.t("h_import_hint"))}</div>
          ${suggestions.length
            ? suggestions
                .map((s, i) => `<label class="check"><input type="checkbox" class="imp-rec" value="${i}">
                  <span>${esc(s.label)}<div class="sub">${esc(s.detail || this._targetLabel(s.data.target))}</div></span></label>`)
                .join("")
            : `<div class="empty">${esc(this.t("h_import_none"))}</div>`}
        </div>
        <div class="dlg-foot"><button class="btn" id="i_close">${esc(this.t("close"))}</button>
          <button class="btn" id="i_add"${suggestions.length ? "" : " disabled"}>${esc(this.t("h_import_run"))}</button>
          <button class="btn primary" id="i_all"${suggestions.length ? "" : " disabled"}>${esc(this.t("h_import_all"))}</button></div>`;
      dlg.querySelector("#i_close").addEventListener("click", () => dlg.close());
      const take = async (boxes) => {
        try {
          for (const box of boxes) {
            const res = await this._hass.callWS({ type: "geburtstage/recipient_upsert", recipient: suggestions[Number(box.value)].data });
            this._holidays = res.holidays;
          }
          dlg.close();
          this._toast(this.t("saved"));
        } catch (err) {
          dlg.close();
          this._toast(this._errorText(err), true);
        }
        this._renderHolidays();
      };
      dlg.querySelector("#i_add").addEventListener("click", () => take(dlg.querySelectorAll(".imp-rec:checked")));
      dlg.querySelector("#i_all").addEventListener("click", () => take(dlg.querySelectorAll(".imp-rec")));
      dlg.showModal();
    },
  });
}
