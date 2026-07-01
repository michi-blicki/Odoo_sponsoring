# Copilot Instructions - sponsoring (Odoo 18 CE)

## Zweck dieser Datei
Diese Datei ist der operative Wiedereinstieg für dieses Add-On. Sie ist bewusst **kritisch, hinterfragend und faktenbasiert** aufgebaut.

## Business Case des Add-Ons
* Als Verein will ich die Sponsoring Verträge zwischen dem Verein und den Sponsoren verwalten
* Als Finanzspezialist des Vereins will ich rechtzeitig die nächste fällige Rechnung dem Sponsor übermittelt
* Als Finanzspezialist will ich bei Sponsorenverträgen, deren Gesamtbetrag vom Sponsor direkt beglichen wurde und deren Laufzeit über mehrere Geschäftsperioden hinweg geht, die Anteile des Gesamtbetrags, welche auf folgende Geschäftsperioden fallen, transitorisch abgrenzen können
* Als Präsident des Vereins will ich periodisch eine Übersicht über das Sponsoring erhalten, welche die wichtigsten Kennzahlen zum Sponsoring enthält
* Als Administrator des Vereins will ich, dass möglichst wenig Aufwand auf den Finanzspezialisten und den Administrator abfällt. Hierzu gehört auch eine intelligente Automatisierung von Subprozessen im Sponsoring Addon.

## Arbeitsmodus
1. **Keine Annahmen treffen.** Nur auf Basis von Code, Manifest, Security-Regeln und dokumentierten Anforderungen arbeiten.
2. **Bei Unklarheiten immer Rückfragen stellen,** bevor an einem Code oder einem Dokument etwas geändert wird.
3. **Scope diszipliniert einhalten:** nur Standard-Odoo + OCA, keine zusätzlichen Fremdabhängigkeiten ohne explizite Freigabe.
4. **Enterprise-Level Qualität** einhalten: Sicherheit, Nachvollziehbarkeit, saubere Migration (sofern notwendig). Quick-Fixes sind verboten, sofern nicht effektiv aussreichend.
5. **Sprache Textbausteine**: Textelemente werden im Source Code immer in Englisch formuliert. Text werden erst in der Übersetzungsphase in andere Sprachcen übersetzt. Es gibt ausschliesslich englische Textelemente im Code.

## Faktenlage (Stand Codebasis):
* Modul: `sponsoring`
* Odoo-Version: 18.0
* Edition-Ziel: Community Edition
* Manifest-Version: 18.0.0.1.0
* Lizenz im Manifest: OPL-1
* README-Status: `under heavy development`

## Abhängige Odoo CE Module
* `account`

## Technischer Überblick (nur verifizierte Punkte)

## Datenmodell
### Modell `sponsoring_contract`
#### Feldliste
| Name | Definition | Beschreibung |
|------|------------|--------------|
| sponsor | fields.Many2one(comodel_name='res.partner', required=True) | Verknüpfung zum Halter des Sponsoring Vertrags |
| date_start | fields.Date(required=True) | Startdatum des Vertrags |
| date_end   | fields.Date(required=True) | Enddatum des Vertrags |
| payment_period | fields.Many2one(comodel_name='sponsoring_contract_pperiod') | Perioden der wiederholenden Zahlungen des Sponsoring Vertrags |
| is_fully_payed | fields.Boolean(required=True, default=False) | Ist der Vertrag vollständig beglichen?
| total_amount | fields.Monetary(required=True) | Gesamtbetrag des Sponsoring Vertrags |
| status | fields.Enumeration(selection=[('new', 'New'), ('ready', 'ready'), ('signed', 'signed'), ('active', 'active'), ('renewal', 'renewal'), ('closed', 'closed'), ('archived', 'archived')]) | Status des Sponsorenvertrags |
| notes | fields.Text(required=False) | Notizen und interne Bemerkungen |
| invoice_ids | fields.One2many(comodel_name='account_invoice', required=False | Rechnungen, welche zu diesem Sponsoring Vertrag erstellt wurden |
| document_ids | fields.One2many(comodel_name='sponsoring_contract_documents', required=False) | Verknüpfung zur Ablage der Vertragsdokumente |
