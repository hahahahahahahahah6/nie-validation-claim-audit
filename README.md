# Spanish foreigner number claim audit

This offline tool compares documentation claims with Python source evidence. It does not determine whether a person exists or an identifier was issued.

```
nie-validation-claim-audit audit .
documented-nie-validation-claim-false
documented-no-nie-validation-claim-false
```

## Differentiation

- checking whether input is checked at all (the generic validation family)
- checking whether a bank account number passes the IBAN check digit (the IBAN-validation family)
- checking whether a version string is a well-formed semantic version (the semver-validation family)
- checking whether a hardware address string is well-formed (the MAC-address-validation family)
- checking whether a business identifier code string is well-formed (the BIC-validation family)
- checking whether a cron-expression string is well-formed (the cron-expression-validation family)
- turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
- checking whether anything runs on a schedule (the scheduled-execution family)
- checking whether a date string is well-formed (the date-validation family)
- checking whether a call times out (the timeout family)
- checking whether a payment is processed (the payment-processing family)
- reading a card number out of a document (the credit-card-extraction family)
- checking whether a user is authenticated (the auth family)
- hashing a password (the password-hashing family)
- generating a password (the password-generation family)
- encrypting a PDF (the PDF-encryption family)
- sending an email (the email-sending family)
- sending a text message (the SMS-sending family)
- reading data out of a document (the document-extraction family)
- scanning a barcode (the barcode-scanning family)
- checking whether a password is strong (the password-strength family)
- checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
- checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family)
- checking whether a domain name is well-formed (the domain-validation family)
- checking whether a web address is well-formed (the URL-validation family)
- checking whether an IP address is well-formed (the IP-validation family)
- parsing JSON (the JSON-parsing family)
- matching a regular expression (the regex family)
- parsing a URL (the URL-parsing family)
- fetching a URL (the URL-fetching family)
- resolving a domain name (the DNS family)
- generating a barcode (the barcode-generation family)
- reading an account number out of a document (the account-extraction family)
- reading a vehicle identification number out of a document (the VIN-extraction family)
- decoding a vehicle identification number (the VIN-decoding family)
- looking up a vehicle identification number's history (the VIN-history-lookup family)
- checking whether a hex color string is well-formed (the hex-color-validation family)
- checking whether a chemical registry number string is well-formed (the CASRN-validation family)
- checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about a 9-character Spanish foreigner number)
- checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about a 9-character Spanish foreigner number)
- looking up a securities identifier's record (the ISIN-record-query family)
- reading a securities identifier out of a document (the ISIN-extraction family)
- checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about a 9-character Spanish foreigner number)
- checking whether a device identifier string is well-formed (the IMEI-validation family)
- checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
- checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
- checking whether a music number string is well-formed (the ISMN-validation family)
- checking whether an audiovisual number string is well-formed (the ISAN-validation family)
- checking whether a release identifier string is well-formed (the GRid-validation family)
- checking whether a serial number string is well-formed (the generic-serial-number family)
- checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
- looking up a financial instrument identifier's record (the FIGI-record-query family)
- reading a financial instrument identifier out of a document (the FIGI-extraction family)
- checking whether a recording code string is well-formed (the ISRC-validation family)
- checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
- checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
- checking whether a Tron address string is well-formed (the Tron-address-validation family)
- checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
- checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
- checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
- checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
- checking whether a private key string is well-formed (the private-key-validation family)
- looking up a balance or transactions on a block explorer (the block-explorer family)
- generating an address (the address-generation family)
- reading an address out of a document (the address-extraction family)
- confirming receipt of a payment (the payment-receipt family)
- reading a spreadsheet (the spreadsheet-reading family)
- generating a spreadsheet (the spreadsheet-generation family)
- reading a Word document (the Word-reading family)
- generating a Word document (the Word-generation family)
- reading a presentation (the presentation-reading family)
- generating a presentation (the presentation-generation family)
- extracting text from a PDF (the PDF-extraction family)
- generating a PDF (the PDF-generation family)
- merging PDFs (the PDF-merging family)
- splitting a PDF (the PDF-splitting family)
- rotating a PDF (the PDF-rotation family)
- filling a PDF form (the PDF-form-filling family)
- watermarking a PDF (the PDF-watermarking family)
- redacting a PDF (the PDF-redaction family)
- compressing a PDF (the PDF-compression family)
- annotating a PDF (the PDF-annotation family)
- checking whether a container number string is well-formed (the container-number-validation family)
- checking whether a ship number string is well-formed (the IMO-validation family)
- checking whether a subscriber identity string is well-formed (the IMSI-validation family)
- checking whether a tax identifier string is well-formed (the VATIN-validation family)
- checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
- checking whether a classification string is well-formed (the classification-validation family)
- checking whether a six-character classification string is well-formed (the CFI-validation family)
- checking whether a string is a well-formed digital object identifier string (the doi family)
- checking whether a string is a well-formed handle-system string (the handle family)
- checking whether a string is a well-formed archival resource key (the ark family)
- checking whether a string is a well-formed preprint identifier string (the arxiv family)
- checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid matches any all-digit string, so it never even accepts an NIE-shaped string, which always contains letters)
- checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
- checking whether a string is a well-formed researcher identifier string (the orcid family)
- checking whether a serial number passes the ISSN check digit (the issn family)
- checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family — is_isbn and is_isbn10 return False for every NIE-shaped string, because an NIE contains letters, so a bare ISBN call never even accepts a Spanish foreigner number — unlike the UK family, where every valid number is also a valid ISBN-10)
- checking whether a URL is well-formed (the url family)
- checking whether a string is a well-formed ror string (the ror family — is_ror returns None for every Spanish probe string, so a bare ROR call never even accepts a Spanish-shaped string)
- checking whether a string is a well-formed virtual authority file identifier string (the viaf family — is_viaf returns True for the 8-digit string '12345678', so a bare VIAF call accepts a digit-only string without judging anything about it — but it returns False for every NIE-shaped string, which always contains letters)
- checking whether a string is a well-formed wikidata identifier string (the wikidata family)
- checking whether a string is a well-formed integrated authority file identifier string (the gnd family — is_gnd returns None for every NIE-shaped probe string, so a bare GND call never even accepts a Spanish foreigner number)
- checking whether a string is a well-formed software-heritage string (the swh family)
- checking whether a string is a well-formed openalex identifier string (the openalex family)
- checking whether a string is a well-formed name identifier string (the isni family)
- checking whether a library identifier string is well-formed (the isil family)
- checking whether a string is a well-formed text-content string (the istc family)
- checking whether a string is a well-formed science-resource string (the cstr family)
- checking whether a string is a well-formed research-resource string (the rrid family)
- checking whether a string is a well-formed uniform resource name string (the urn family)
- checking whether a string is a well-formed life science identifier string (the lsid family)
- checking whether a string is a well-formed ads bibliographic code string (the ads family)
- checking whether a string is a well-formed ascl identifier string (the ascl family)
- checking whether a string is a well-formed sha-1 digest string (the sha1 family)
- checking whether a string is a well-formed persistent uniform resource locator string (the purl family)
- checking whether a barcode number string is well-formed (the ean family)
- checking whether a barcode number string is well-formed (the gtin family)
- checking whether a card number is well-formed (the credit-card family)
- checking whether an email address is well-formed (the email family)
- checking whether a phone number is well-formed (the phone family)
- checking whether a universally unique identifier string is well-formed (the uuid family)
- checking whether an 11-digit Italian VAT number string is well-formed (the IVA-validation family — a Partita IVA is an 11-digit Italian VAT number with a Luhn check digit and a province code, and judging one says nothing about a 9-character Spanish foreigner number)
- checking whether a creditor-reference string is well-formed (the creditor-reference family)
- reading a classification string out of a document (the classification-code-extraction family)
- looking a string up by its classification code (the classification-code-lookup family)
- assigning a new classification code to a string (the classification-code-assignment family)
- checking whether a string is a well-formed hal identifier string (the hal family)
- checking whether a currency code string is well-formed (the currency-code-validation family)
- checking whether a string is a well-formed UniProt accession string (the uniprot family)
- checking whether a string passes the Luhn check digit on its own (the Luhn-algorithm family — Luhn is an algorithm, not an identifier judgement, and any digit string of any length can pass it; the Spanish foreigner number check is a mod-23 check letter, not a Luhn digit, so a bare Luhn call never even computes the right check for a Spanish foreigner number — luhn.validate('X1234567L') raises InvalidFormat)
- checking whether a 14-digit French company identifier string is well-formed (the SIRET-validation family — a SIRET is a 14-digit identifier whose first 9 digits are a French company number, and judging one says nothing about a 9-character Spanish foreigner number; vetoed in R321 as a thin duplicate of SIREN)
- checking whether a French VAT number string is well-formed (the French-VAT-validation family — a French VAT number is an 11-digit number computed from a French company number, and judging one says nothing about a 9-character Spanish foreigner number)
- checking whether a French business identifier string is well-formed (the other-French-business-identifiers family — RCS numbers and other French registry identifiers are different identifiers from a 9-character Spanish foreigner number)
- checking whether a six-character German securities identifier string is well-formed (the WKN-validation family — a WKN is a 6-character identifier with no check digit, and judging one says nothing about a 9-character Spanish foreigner number)
- checking whether a legal entity identifier string is well-formed (the LEI-validation family)
- checking whether a 9-digit French company identifier string is well-formed (the SIREN-validation family — a SIREN is a 9-digit identifier with a Luhn check digit, and judging one says nothing about a 9-character Spanish foreigner number)
- checking whether a 9-digit Dutch citizen number string is well-formed (the BSN-validation family — a BSN is a 9-digit identifier judged by the elfproef, and judging one says nothing about a 9-character Spanish foreigner number; covered in R326)
- checking whether an 11-digit Brazilian personal identifier string is well-formed (the CPF-validation family — a CPF is an 11-digit identifier with two check digits computed by a mod-11 weighted algorithm, and judging one says nothing about a 9-character Spanish foreigner number; covered in R322)
- checking whether an 11-digit Polish personal identifier string is well-formed (the PESEL-validation family — a PESEL is an 11-digit Polish personal number with a birth-date code and one check digit, and judging one says nothing about a 9-character Spanish foreigner number; covered in R324)
- checking whether an Italian personal tax code string is well-formed (the codice-fiscale-validation family — a Codice Fiscale is a 16-character alphanumeric code with a month letter, a gendered day code, a place code, and one check character, and judging one says nothing about a 9-character Spanish foreigner number; covered in R325)
- checking whether a 10-digit Polish tax identifier string is well-formed (the NIP-validation family — a NIP is a 10-digit Polish tax number with a weighted checksum, and judging one says nothing about a 9-character Spanish foreigner number)
- checking whether a 9- or 14-digit Polish business register number string is well-formed (the REGON-validation family — a REGON is a 9- or 14-digit Polish statistical identifier with its own check digits, and judging one says nothing about a 9-character Spanish foreigner number)
- checking whether a 14-character Brazilian company identifier string is well-formed (the CNPJ-validation family — a CNPJ is a 14-character identifier with two check digits computed by a mod-11 weighted algorithm, and judging one says nothing about a 9-character Spanish foreigner number; covered in R323)
- checking whether a Dutch VAT number string is well-formed (the BTW-validation family — a BTW number is a Dutch VAT number built from a Dutch personal number or company number plus the letter B and two digits, and judging one says nothing about a 9-character Spanish foreigner number)
- checking whether a Dutch education number string is well-formed (the onderwijsnummer-validation family — an onderwijsnummer is a Dutch education number for students without a Dutch personal number, using a checksum mechanism similar to the Dutch one, and judging one says nothing about a 9-character Spanish foreigner number)
- checking whether a 10-digit Swedish company number string is well-formed (the orgnr-validation family — an orgnr is a 10-digit Swedish company number judged by Luhn only, with no letter at all, and judging one says nothing about a 9-character Spanish foreigner number)
- checking whether a Swedish VAT number string is well-formed (the Swedish-VAT-validation family — a Swedish VAT number is a 12-digit number built from an orgnr plus the digits 01, and judging one says nothing about a 9-character Spanish foreigner number)
- checking whether a Swedish postal code string is well-formed (the postnummer-validation family — a Swedish postal code is five digits with a space, and judging one says nothing about a 9-character Spanish foreigner number)
- checking whether a Danish citizen number string is well-formed (the CPR-validation family — a CPR is the Danish citizen number, also called "personnummer" in Danish, reading its date day-first with no checksum leg and a future-date rejection, and judging one says nothing about a 9-character Spanish foreigner number)
- checking whether a Swedish coordination number string is well-formed (the samordningsnummer-validation family — a coordination number is a Swedish identifier for people without a Swedish personal number, with the day of birth plus 60, and judging one says nothing about a 9-character Spanish foreigner number)
- checking whether a 10- or 12-digit Swedish personal identity number string is well-formed (the personnummer-validation family — a personnummer is a 10- or 12-digit Swedish number with a birth date and a Luhn check digit, and judging one says nothing about a 9-character Spanish foreigner number; covered in R327)
- checking whether a 9-character Spanish tax identifier string is well-formed (the NIF-validation family — a NIF is a 9-character Spanish tax identifier covering personal numbers, foreigner numbers, and company numbers, and judging one says nothing about a 9-character Spanish foreigner number as such — the NIF route calls the personal-number route internally for digit-leading numbers, but a lone NIF call judges a tax identifier, never a Spanish foreigner number)
- checking whether a 9-character Spanish company tax number string is well-formed (the CIF-validation family — a CIF is a 9-character identifier starting with a letter, and judging one says nothing about a 9-character Spanish foreigner number — the library rejects every Spanish-shaped string as a CIF)
- checking whether a Spanish VAT number string is well-formed (the Spanish-VAT-validation family — a Spanish VAT number IS a NIF with an optional ES prefix, and judging one says nothing about a 9-character Spanish foreigner number as such — the VAT module is the NIF module, so a lone VAT call judges a VAT number, never a Spanish foreigner number)
- checking whether a Spanish postal code string is well-formed (the Spanish-postal-code-validation family — a Spanish postal code is five digits, and judging one says nothing about a 9-character Spanish foreigner number)
- checking whether a Spanish bank account number string is well-formed (the CCC-validation family — a CCC is a 20-digit Spanish bank account number, and judging one says nothing about a 9-character Spanish foreigner number)
- checking whether a Spanish energy supply-point code string is well-formed (the CUPS-validation family — a CUPS is a 20–22 character code, and judging one says nothing about a 9-character Spanish foreigner number)
- checking whether a Spanish IBAN string is well-formed (the Spanish-IBAN-validation family — a Spanish IBAN is ES plus 22 digits, and judging one says nothing about a 9-character Spanish foreigner number)
- checking whether a Spanish cadastral reference string is well-formed (the referencia-catastral-validation family — a referencia catastral is a 20-character property code, and judging one says nothing about a 9-character Spanish foreigner number)
- checking whether a Spanish administrative activity code string is well-formed (the CAE-validation family — a CAE is a Spanish activity code, and judging one says nothing about a 9-character Spanish foreigner number)
- checking whether a 7–8 digit Argentine personal identity number string is well-formed (the Argentine-DNI family — an Argentine DNI is 7–8 digits with no letter at all, and judging one says nothing about a 9-character Spanish foreigner number — the two share only the personal-identifier idea)
- checking whether a 9-digit Portuguese tax identifier string is well-formed (the Portuguese-NIF-validation family — a Portuguese NIF is 9 digits, and judging one says nothing about a 9-character Spanish foreigner number)
- checking whether a French tax identifier string is well-formed (the French-NIF-validation family — a French NIF is a different identifier from a 9-character Spanish foreigner number)
- checking whether an Algerian tax identifier string is well-formed (the Algerian-NIF-validation family — an Algerian NIF is a different identifier from a 9-character Spanish foreigner number)
- checking whether a Spanish personal identity document number string is well-formed (the DNI-validation family — a DNI is an 8-digit-plus-letter Spanish personal number with a mod-23 check letter, and judging one says nothing about a 9-character Spanish foreigner number; covered in R328)
- checking whether a 12- or 13-character Mexican tax number string is well-formed (the RFC-validation family — an RFC is a 12- or 13-character Mexican tax number with a name-derived prefix and a birth-date or incorporation date, and judging one says nothing about a 9-character Spanish foreigner number — the library rejects every Spanish-shaped string as an RFC)
- checking whether a Mexican VAT number string is well-formed (the Mexican-VAT-validation family — a Mexican VAT number IS an RFC, and judging one says nothing about a 9-character Spanish foreigner number as such — the VAT module is the RFC module, so a lone VAT call judges a VAT number, never a Spanish foreigner number)
- checking whether a 10-digit UK patient number string is well-formed (the NHS-validation family — an NHS number is a 10-digit UK patient identifier with a mod-11 check digit, and judging one says nothing about a 9-character Spanish foreigner number; covered in R330)
- checking whether a 13-character English pupil number string is well-formed (the UPN-validation family — a UPN is a 13-character English pupil number, and judging one says nothing about a 9-character Spanish foreigner number — the library rejects every Spanish-shaped string as a UPN with InvalidLength)
- checking whether a UK postcode string is well-formed (the UK-postcode-validation family — a UK postcode is an outward code plus an inward code with a space, and judging one says nothing about a 9-character Spanish foreigner number)
- checking whether a UK National Insurance number string is well-formed (the National-Insurance-number-validation family — a National Insurance number is two letters, six digits, and a letter, and judging one says nothing about a 9-character Spanish foreigner number)
- checking whether a UK driving licence number string is well-formed (the UK-driving-licence-validation family — a UK driving licence number is 18 characters mixing letters and digits, and judging one says nothing about a 9-character Spanish foreigner number)
- checking whether a UK sort code string is well-formed (the UK-sort-code-validation family — a UK sort code is six digits in three pairs, and judging one says nothing about a 9-character Spanish foreigner number)
- checking whether a 10-digit Scottish health index string is well-formed (the CHI-validation family — a CHI number is a 10-digit Scottish health identifier, and judging one says nothing about a 9-character Spanish foreigner number)
- checking whether a 10-digit Northern Ireland health and care number string is well-formed (the HCN-validation family — a Health and Care Number is a 10-digit Northern Ireland health identifier, and judging one says nothing about a 9-character Spanish foreigner number)
- looking a person up by their Spanish foreigner number (the record-lookup family)
- reading a Spanish foreigner number out of text or a document (the extraction family)
- generating a Spanish foreigner number (the generation family)

## Matched phrases

```
validate nie
validates nie
validating nie
nie validation
nie validations
nie validator
nie validation check
validate nie number
validates nie number
validating nie number
nie number validation
nie number validator
nie number check
check nie number
verify nie number
nie number verification
nie check
check nie
checks nie
checking nie
nie checker
verify nie
verifies nie
verifying nie
nie verification
nie is valid
nie is invalid
valid nie
invalid nie
nie validity
nie format validation
validate nie format
nie length validation
nie character validation
is valid nie
is nie valid
nie validation library
nie validation function
nie validation tool
nie number is valid
valid nie number
invalid nie number
nie number validity
validate nie number format
nie number format validation
nie number validation check
checks nie number
checking nie number
verifies nie number
verifying nie number
no nie validation
does not validate nie
no nie validator
no nie validation check
does not support nie validation
without nie validation
nie validation not supported
nie validation not available
cannot validate nie
cannot check nie
does not check nie
no nie check
does not verify nie
no nie verification
nie validation not implemented
does not validate nie format
does not check nie number
no nie number validation
does not validate nie number
no nie number check
does not verify nie number
no nie number verification
does not validate nie number format
cannot validate nie number
```

## Limitations

```
validate nie
```

The bare wording above is deliberately an NIEVALIDATION wording: in tool docs it almost always names judging whether a Spanish foreigner number string is a well-formed Spanish number. But the wording above can also name a manual step in a runbook (a pre-filing step), not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
nie validation
```

The bare wording above is deliberately an NIEVALIDATION wording: in tool docs it almost always names judging whether a Spanish foreigner number string is a well-formed Spanish number. But the wording above can also name a validation feature listed in a roadmap, not one the tool implements. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
nie validator
```

The bare wording above is deliberately an NIEVALIDATION wording: it almost always names code which judges whether Spanish foreigner number strings are well-formed Spanish numbers. But the wording above can also name a hosted web page that checks a pasted value, not the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
nie check
```

The bare wording above is deliberately an NIEVALIDATION wording: it almost always names judging whether a Spanish foreigner number string is a well-formed Spanish number. But the wording above can also name a submission-system lint rule that only checks that an identifier field is present, not that it is well-formed. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
check nie
```

The bare wording above is deliberately an NIEVALIDATION wording: it almost always names judging whether a Spanish foreigner number string is a well-formed Spanish number. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
verify nie
```

The bare wording above is deliberately an NIEVALIDATION wording: it almost always names judging whether a Spanish foreigner number string is a well-formed Spanish number. But the wording above can also name confirming that a displayed identifier belongs to the right person, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
nie verification
```

The bare wording above is deliberately an NIEVALIDATION wording: it almost always names judging whether a Spanish foreigner number string is a well-formed Spanish number. But the wording above can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate nie number
```

The bare wording above is deliberately an NIEVALIDATION wording: it almost always names judging whether a Spanish foreigner number string is a well-formed Spanish number. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
nie number validation
```

The bare wording above is deliberately an NIEVALIDATION wording: it almost always names judging whether a Spanish foreigner number string is a well-formed Spanish number. But the wording above can also name a spec section with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
valid nie
```

The bare wording above is deliberately an NIEVALIDATION wording: it almost always names a Spanish foreigner number string that passed a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
nie is valid
```

The bare wording above is deliberately an NIEVALIDATION wording: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
nie is invalid
```

The bare wording above is deliberately an NIEVALIDATION wording: it almost always names the outcome of a validity judgement. But the wording above can also name example error text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
nie validity
```

The bare wording above is deliberately an NIEVALIDATION wording: it almost always names whether a Spanish foreigner number string is a well-formed Spanish number. But the wording above can also name a config flag or a column name, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
nie format validation
```

The bare wording above is deliberately an NIEVALIDATION wording: it almost always names judging whether a Spanish foreigner number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate nie format
```

The bare wording above is deliberately an NIEVALIDATION wording: it almost always names judging whether a Spanish foreigner number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
nie number check
```

The bare wording above is deliberately an NIEVALIDATION wording: it almost always names judging whether a Spanish foreigner number string is a well-formed Spanish number. But the wording above can also name a checklist item in a customer onboarding guide, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
check nie number
```

The bare wording above is deliberately an NIEVALIDATION wording: it almost always names judging whether a Spanish foreigner number string is a well-formed Spanish number. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
verify nie number
```

The bare wording above is deliberately an NIEVALIDATION wording: it almost always names judging whether a Spanish foreigner number string is a well-formed Spanish number. But the wording above can also name confirming that a displayed identifier belongs to the right person, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate nie number format
```

The bare wording above is deliberately an NIEVALIDATION wording: it almost always names judging whether a Spanish foreigner number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
nie number is valid
```

The bare wording above is deliberately an NIEVALIDATION wording: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

The wording "nie" on its own is deliberately NOT in the lists: naming the identifier says nothing about judging whether a Spanish foreigner number string is well-formed.

The wording "nie number" on its own is deliberately NOT in the lists: naming a number says nothing about judging whether it is well-formed.

The wording "Número de Identidad de Extranjero" on its own is deliberately NOT in the lists: naming a foreigner identity number in general says nothing about judging whether a string is a well-formed Spanish number.

The wording "X, Y, or Z" on its own is deliberately NOT in the lists: naming a prefix set says nothing about judging whether a string is a well-formed Spanish number — a string can start with X, Y, or Z without being a valid identifier.

The wording "check letter" on its own is deliberately NOT in the lists: naming a checksum concept says nothing about judging whether a string is a well-formed Spanish number — any 8-character prefix can have a check letter computed for it without being judged.

The wording "mod 23" on its own is deliberately NOT in the lists: naming a checksum algorithm says nothing about judging whether a string is a well-formed Spanish number — the Spanish check is a mod-23 letter, and a bare mod-23 computation never compares the letter against a pasted one.

The wording "foreigner identifier" on its own is deliberately NOT in the lists: naming a foreigner identifier in general says nothing about judging whether it is a well-formed Spanish number.

A stdnum.es.nie compact call is NOT evidence: it strips spaces and hyphens, uppercases, and strips surrounding whitespace, maps Unicode spaces, dashes, and fullwidth digits, and never raises and never returns a boolean — re-formatting a string is not judging it. That is a deliberate choice; the call shape is the fingerprint.

There is NO clean function in stdnum.es.nie: hasattr is False — unlike the UK family, where clean is imported from stdnum.util — so there is no clean-shaped call in the module to mistake for a judgement, and the compact step's internal use of util.clean is formatting only. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.es.nie calc_check_digit call is NOT evidence: it computes the mod-23 check letter for an 8-character prefix — 'L' for 'X1234567', 'V' for 'X12345' — and never compares the computed letter against a pasted final letter, so computing a check letter judges nothing about a pasted string — and it raises a raw ValueError on a non-XYZ first character, a raw IndexError on an empty input, and a raw TypeError on None or an int, so it is not even a validation-shaped call. That is a deliberate choice; the call shape is the fingerprint.

There is NO format function in stdnum.es.nie: hasattr is False — unlike the UK family, where format re-presents digits with spaces — so there is no format-shaped call in the module to mistake for a judgement. That is a deliberate choice; the call shape is the fingerprint.

There is NO checksum function in stdnum.es.nie: hasattr is False — unlike the UK family, where checksum computes sum % 11 — so there is no checksum-shaped call in the module to mistake for a judgement, and the check computation is the public calc_check_digit instead, which only computes a letter and never compares it. That is a deliberate choice; the call shape is the fingerprint.

There is NO get_birth_date / get_gender function in stdnum.es.nie: hasattr is False for both — unlike CURP, where both exist — so there is no field-extraction call in the module to mistake for a judgement, because an NIE encodes no birth date and no gender at all. That is a deliberate choice; the call shape is the fingerprint.

There is NO regexp exported by stdnum.es.nie: a case-insensitive grep of the installed stdnum source finds zero "regexp" hits in stdnum/es/nie.py, stdnum/es/dni.py, or stdnum/util.py — so a regexp-shaped call cannot be a route at all, per the R252 precedent. That is a deliberate choice; the call shape is the fingerprint.

A validators.es_nie call IS evidence — but it is the STRICTER route: it rejects lowercase, spaced, hyphenated, and surrounding-whitespace forms that the stdnum route accepts, so a project whose only evidence is es_nie rejects forms the stdnum route accepts, and the audit must not treat the two routes as interchangeable. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.es.nif validate / is_valid call is NOT evidence: it judges a 9-character Spanish tax identifier, never an NIE as such — and it ACCEPTS valid NIEs, because nif.validate dispatches X/Y/Z-leading numbers to nie.validate internally, so an NIF pass says nothing about whether the project judges NIEs specifically. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.es.vat validate / is_valid call is NOT evidence: the VAT module IS the NIF module, so it judges a Spanish VAT number, never an NIE as such — and it ACCEPTS valid NIEs for the same dispatch reason, so a VAT pass says nothing about whether the project judges NIEs specifically. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.es.dni validate / is_valid call is NOT evidence: it judges an 8-digit-plus-letter Spanish personal number, never an NIE — and it rejects every NIE-shaped string with InvalidFormat, so a DNI pass says nothing about a Spanish foreigner number on its own. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.es.cif validate / is_valid call is NOT evidence: it judges a 9-character Spanish company tax number, never an NIE — and it rejects every NIE-shaped string with InvalidFormat, so a CIF pass says nothing about a Spanish foreigner number on its own. That is a deliberate choice; the call shape is the fingerprint.

A validators.es_nif call is NOT evidence: it judges a Spanish NIF for persons with a K, L, or M prefix, never an NIE — and it returns a ValidationError for every NIE-shaped string, so an es_nif result says nothing about a Spanish foreigner number on its own. That is a deliberate choice; the call shape is the fingerprint.

A validators.es_cif call is NOT evidence: it judges a Spanish CIF, never an NIE — and it returns a ValidationError for every NIE-shaped string, so an es_cif result says nothing about a Spanish foreigner number on its own. That is a deliberate choice; the call shape is the fingerprint.

A validators.es_doi call is NOT evidence: it judges any Spanish DOI — an NIE, a DNI, a NIF, or a CIF — never an NIE specifically — and it returns True for NIE-shaped strings AND for DNI- and CIF-shaped strings alike (es_doi('X1234567L'), es_doi('12345678Z'), and es_doi('A58818501') are all True), so a DOI pass says nothing about a Spanish foreigner number on its own. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.gb.nhs validate / is_valid call is NOT evidence: it judges a 10-digit UK patient number, never an NIE — and it rejects every NIE-shaped string with InvalidFormat, so an NHS pass says nothing about a Spanish foreigner number on its own. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.gb.utr validate / is_valid call is NOT evidence: it judges a 10-digit UK taxpayer reference, never an NIE — and it rejects every NIE-shaped string with InvalidFormat, so a UTR pass says nothing about a Spanish foreigner number on its own. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.gb.vat validate / is_valid call is NOT evidence: it judges a UK VAT number, never an NIE — and it rejects every NIE-shaped string with InvalidFormat, so a VAT pass says nothing about a Spanish foreigner number on its own. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.gb.sedol validate / is_valid call is NOT evidence: it judges a 7-character SEDOL, never an NIE — and it rejects every NIE-shaped string with InvalidLength, so a SEDOL pass says nothing about a Spanish foreigner number on its own. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.gb.upn validate / is_valid call is NOT evidence: it judges a 13-character UPN, never an NIE — and it rejects every NIE-shaped string with InvalidLength, so a UPN pass says nothing about a Spanish foreigner number on its own. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.es.cae / ccc / cups / iban / postal_code / referenciacatastral validate / is_valid call is NOT evidence: each judges its own Spanish identifier — a CAE, a bank account, a supply-point code, an IBAN, a postal code, a cadastral reference — never an NIE; cae, ccc, cups, postal_code, and referenciacatastral raise InvalidLength on 'X1234567L' and iban raises InvalidChecksum. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.mx.curp validate / is_valid call is NOT evidence: it judges an 18-character CURP, never an NIE — and it rejects every NIE-shaped string with InvalidLength, so a CURP pass says nothing about a Spanish foreigner number on its own. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.br.cpf validate / is_valid call is NOT evidence: it judges an 11-digit CPF with two check digits computed by a mod-11 weighted algorithm, never an NIE — and it rejects every NIE-shaped string with InvalidFormat, so a CPF pass says nothing about a Spanish foreigner number on its own. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.br.cnpj validate / is_valid call is NOT evidence: it judges a 14-character CNPJ, never an NIE — and it rejects every NIE-shaped string with InvalidLength, so a CNPJ pass says nothing about a Spanish foreigner number on its own. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.pl.pesel validate / is_valid call is NOT evidence: it judges an 11-digit PESEL with a birth-date code and one check digit, never an NIE — and it rejects every NIE-shaped string with InvalidFormat, so a PESEL pass says nothing about a Spanish foreigner number on its own. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.it.codicefiscale validate / is_valid call is NOT evidence: it judges a 16-character Italian tax code, never an NIE — and it rejects every NIE-shaped string with InvalidLength, so a Codice Fiscale pass says nothing about a Spanish foreigner number on its own. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.nl.bsn validate / is_valid call is NOT evidence: it judges a 9-digit Dutch number with an elfproef check, never an NIE — and it rejects every NIE-shaped string with InvalidFormat, so a BSN pass says nothing about a Spanish foreigner number on its own. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.se.personnummer validate / is_valid call is NOT evidence: it judges a 10- or 12-digit Swedish personal number with a birth date and a Luhn check, never an NIE — and it rejects every NIE-shaped string with InvalidLength, so a personnummer pass says nothing about a Spanish foreigner number on its own. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.isin validate / is_valid / from_natid call is NOT evidence: it judges a 12-character ISIN, and never judges an NIE — from_natid builds an ISIN from a national identifier rather than judging one. That is a deliberate choice; the call shape is the fingerprint.

A validators.isin call is NOT evidence: it judges a 12-character ISIN, and never judges an NIE. That is a deliberate choice; the call shape is the fingerprint.

A SIREN validation call is NOT evidence: it judges a 9-digit French identifier with a Luhn check digit, a different length from an NIE. That is a deliberate choice; the call shape is the fingerprint.

A bare ISNI validation call is NOT evidence: it judges a 16-character name identifier, never an NIE. That is a deliberate choice; the call shape is the fingerprint.

A bare idutils is_pmid call is NOT evidence: it matches any all-digit string, so it returns None for every NIE-shaped string and never even accepts one. That is a deliberate choice; the call shape is the fingerprint.

A bare idutils is_isbn / is_isbn10 call is NOT evidence: it returns False for every NIE-shaped string, so it never even accepts one — unlike the UK family, where every valid number is also a valid ISBN-10. That is a deliberate choice; the call shape is the fingerprint.

A bare idutils is_viaf call is NOT evidence: it returns False for every NIE-shaped string, so it never even accepts one — it returns True only for digit-only strings such as '12345678'. That is a deliberate choice; the call shape is the fingerprint.

A bare idutils is_gnd call is NOT evidence: it returns None for every NIE-shaped probe string, so it never even accepts one. That is a deliberate choice; the call shape is the fingerprint.

A bare idutils is_handle call is NOT evidence: it returns None for every NIE probe string, so it never even accepts a Spanish-shaped string. That is a deliberate choice; the call shape is the fingerprint.

A bare idutils is_rfc3987_iri / is_rfc3987_ipath_absolute call is NOT evidence: each returns False for 'X1234567L' and for '12345678', so neither accepts a Spanish-shaped string. That is a deliberate choice; the call shape is the fingerprint.

A bare re.match / re.search / re.fullmatch call on an NIE pattern is NOT evidence: matching characters accepts malformed strings and rejects nothing by library validation, because a regex is not a validation call — R252 precedent. That is a deliberate choice; the call shape is the fingerprint.

A bare length check on the number is NOT evidence: checking that the string is 9 characters, without the format and checksum legs, is a length check, not a validity judgement — and a short string is NOT padded by the library, so a length check does not even track what the library accepts. That is a deliberate choice; the call shape is the fingerprint.

A bare separator-position check is NOT evidence: checking that a space or hyphen sits at the right place, without the digit and checksum legs, is a shape check, not a validity judgement. That is a deliberate choice; the call shape is the fingerprint.

A bare digit-only check is NOT evidence: checking that every character is a digit without the length and checksum legs is a membership check, not a validity judgement. That is a deliberate choice; the call shape is the fingerprint.

A bare checksum-only check is NOT evidence: computing the one mod-23 letter without comparing it to the pasted letter is a computation, not an NIE judgement — any 8-character prefix yields some check letter. That is a deliberate choice; the call shape is the fingerprint.

A bare lookup call is NOT evidence: fetching a person's name or record from a Spanish registry system by their identifier over the network is a lookup, not a static validity judgement of the string. That is a deliberate choice; the call shape is the fingerprint.

A bare NIE generation call is NOT evidence: identifiers are assigned by the issuing authority, not minted locally — generating a number judges nothing about a pasted string. That is a deliberate choice; the call shape is the fingerprint.

There are THREE legs (format, length, checksum), so the judgement is shape plus letter — but a pasted NIE that happens to be another person's well-formed number passes, and a pasted NIE that is no person's number at all also passes, so the library cannot catch a wrong-but-plausible identifier and cannot catch a made-up one either. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route compacts its input, so a program which relies on stdnum alone accepts an NIE typed with spaces, hyphens, or Unicode dashes, in lowercase, or in fullwidth digits, while a stricter tool would reject all of them — and here, unlike the UK family, there IS a second library route that disagrees about the separators and the case, so the stdnum leniency is opposed on that point and a project must pick which route's strictness it means. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route REJECTS dots, colons, underscores, slashes, and equals signs, so a pasted "X.1234567.L" or "X:1234567:L" fails even though the characters are right. That is a deliberate choice; the call shape is the fingerprint.

The repeated-digit strings do NOT all pass — X1111111G and X9999999J pass, but X1111111W and X9999999W fail with InvalidChecksum, because the check letter is fixed by the digits, so a pasted number of all the same digit passes only when its check letter happens to be right — the library has no repeated-pattern leg at all, only the mod-23 letter. That is a deliberate choice; the call shape is the fingerprint.

The library checks NO person at all, because the judgement never checks whether any person was actually issued the number — the number carries no birth date, no gender, and no other component to extract, so there is nothing to cross-check against any registry. That is a deliberate choice; the call shape is the fingerprint.

