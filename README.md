# Argentina Compliance for ERPNext

AFIP (now ARCA) electronic invoicing for ERPNext. The app asks AFIP for the CAE (Código de Autorización Electrónico) from the Sales Invoice, then stores the CAE, its expiry date and the QR code on the invoice. It covers domestic invoices A, B and C and their credit notes.

This is the `version-16` branch, for ERPNext and Frappe version 16. For version 15 use the `version-15` branch.

Built and maintained by [FinByz Tech](https://finbyz.tech/erpnext), an ERPNext partner founded in 2016. Full guide with screenshots: [Argentina Electronic Invoicing in ERPNext](https://finbyz.tech/erpnext/apps/argentina-electronic-invoicing-erpnext-afip-compliance-automation).

## Who it is for

Companies in Argentina that run ERPNext and must issue electronic invoices, and the partners who set ERPNext up for them. ERPNext has no built-in link to AFIP / ARCA, so without an app each invoice is typed again on the AFIP portal and the CAE is copied back by hand.

## What the app adds

### AFIP Setting

- **Credentials**, one row per company: CUIT, company, certificate, private key, Use SandBox Environment (testing or production), token, sign, expiry time and status. A company can appear only once.
- **Generate Token** button in each row. It signs a login request with your certificate (using `openssl`) and gets a token and sign from the AFIP login service (WSAA).
- **Automatic renewal**: a scheduled job renews the tokens of every row every 12 hours.
- **Check AFIP Invoice Number Consistency** (optional): the invoice number must be the last number AFIP authorised plus one, or the request stops.
- **Sales Invoice Naming Series** table: maps each Sales Invoice naming series to its AFIP point of sale (POS number).

### Custom fields

| Document | Fields |
| --- | --- |
| Company | CUIT, VAT status |
| Customer | Document type (CUIT, DNI, CI), VAT status (Registered Responsible, Monotributo Manager, Final Consumer, Exempt, Uncategorized) |
| Sales Invoice | Mode of payment, point of sale, type of invoice, observations, CAE, CAE expiry date (CAEFchVto), QR code |

### E-invoice and credit note

- A **Generate E-Invoice** button on a submitted Sales Invoice that has no CAE yet. On a return invoice the button reads **Generate Credit Note**. The credit note is linked to the original invoice (Return Against), which must already have a CAE.
- The invoice type follows the customer's VAT status:

  | Customer VAT status | AFIP invoice | Credit note |
  | --- | --- | --- |
  | Registered Responsible, Uncategorized | A (1) | A (3) |
  | Final Consumer, Exempt | B (6) | B (8) |
  | Monotributo Manager | C (11) | C (13) |

- VAT rates of 21%, 10.5% and 27% are sent with their AFIP codes. Amounts are sent in pesos (PES).
- After a successful request the CAE, the expiry date and a QR code that points to the AFIP verification page are saved on the invoice.

### Checks and tracking

- A Sales Invoice cannot be saved or submitted when the customer has no Tax ID.
- **Electronic Invoice Log** keeps each AFIP response and error, linked to its invoice.
- **Argentina Integration** workspace under Accounting, with number cards for e-invoices generated and pending. The app has its own tile on the apps screen.
- On install, a 21% VAT sales template ("Standard Sales VAT%") and purchase template ("Standard Purchase VAT%") are created for each company.

### What it does not cover

The app uses the domestic service (wsfev1) only. Export invoices (type E), type M invoices, foreign currency and item-level detail are not sent.

## Requirements

- ERPNext and Frappe version 16 (this branch, `version-16`); version 15 is on the `version-15` branch
- Python 3.14, as Frappe version 16 needs
- `openssl` on the server
- Python packages installed with the app: `zeep`, `qrcode`
- From AFIP / ARCA: a certificate and private key for your CUIT, with the electronic invoicing web service delegated to it, and a point of sale created on the AFIP portal

## Installation

```bash
cd ~/frappe-bench
bench get-app https://github.com/finbyz/argentina_compliance.git --branch version-16
bench --site your-site install-app argentina_compliance
```

On Frappe Cloud, add the app from the [Marketplace](https://cloud.frappe.io/marketplace/apps/argentina_compliance).

## Set-up and first use

1. Open **AFIP Setting** (Argentina Integration workspace).
2. Add a **Credentials** row for your company: CUIT, certificate and private key. Tick **Use SandBox Environment** while you test. Press **Generate Token**.
3. In **Sales Invoice Naming Series**, map each Sales Invoice naming series to its POS number from AFIP.
4. On the **Company**, set the CUIT and VAT status.
5. On each **Customer**, set the Tax ID, document type and VAT status.
6. Create a Sales Invoice, pick the mode of payment and submit it.
7. Press **Generate E-Invoice**. The CAE, its expiry date and the QR code appear on the invoice. For a return invoice made against an invoice that has a CAE, press **Generate Credit Note**.
8. When testing is done, untick the sandbox check and generate a fresh token for production.

## Documentation and support

- Guide: [Argentina Electronic Invoicing in ERPNext](https://finbyz.tech/erpnext/apps/argentina-electronic-invoicing-erpnext-afip-compliance-automation)
- More open-source apps: [ERPNext apps by FinByz](https://finbyz.tech/erpnext/apps)
- Help with set-up or changes: [contact FinByz Tech](https://finbyz.tech/contact)

## License

GNU GPL v3. See [license.txt](license.txt). Copyright FinByz Tech Pvt Ltd.
