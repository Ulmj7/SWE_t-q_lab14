# Ажил 4 — AI-аар өгөгдөл үүсгэх

## Prompt (яг өгсөн хэлбэрээр)

```text
CSV хэлбэрээр яг 20 мөр, name,email,age,country,role баганатай, PII агуулаагүй, бодит мэт боловч бүрэн зохиомол хэрэглэгчийн өгөгдөл өг.
```

## Туслах, загвар, огноо

- Туслах: Cindy (Claude Code, Claude Agent SDK), Orca worker
- Загвар: Claude Sonnet 5.5 (`claude-sonnet-5-5`)
- Огноо: 2026-12-15
- Тэмдэглэл: prompt нь Orca Lead-ийн даалгавар дотор ирсэн. Хариуг нэг удаа үүсгэж, засаагүй.

## Хариу (verbatim)

```csv
name,email,age,country,role
Nomin Tsagaanbulag,nomin.tsagaanbulag@example.com,24,Mongolia,developer
Temuulen Erdenekhairkhan,temuulen.erdenekhairkhan@example.org,31,Mongolia,tester
Liam Harrowgate,liam.harrowgate@example.net,29,Canada,designer
Maya Thornquist,maya.thornquist@example.com,42,United States,manager
Kenji Amamori,kenji.amamori@example.org,36,Japan,analyst
Jiwoo Haneulbit,jiwoo.haneulbit@example.net,27,South Korea,developer
Priya Nandurkesh,priya.nandurkesh@example.com,33,India,tester
Lukas Brennhagen,lukas.brennhagen@example.org,45,Germany,admin
Camille Verrechaud,camille.verrechaud@example.net,22,France,support
Mateo Quintaviva,mateo.quintaviva@example.com,38,Spain,developer
Beatriz Almadouro,beatriz.almadouro@example.org,51,Brazil,manager
Amara Okwuleze,amara.okwuleze@example.net,26,Nigeria,analyst
Nadia Farouzen,nadia.farouzen@example.com,34,Egypt,designer
Sofia Marenghetti,sofia.marenghetti@example.org,48,Italy,admin
Oskar Lindqvarn,oskar.lindqvarn@example.net,30,Sweden,developer
Ruby Ashcombe,ruby.ashcombe@example.com,57,New Zealand,manager
Jack Pemberlow,jack.pemberlow@example.org,23,Australia,support
Elif Sarmasik,elif.sarmasik@example.net,40,Turkey,analyst
Ximena Robledano,ximena.robledano@example.com,35,Mexico,designer
Zofia Wielgorad,zofia.wielgorad@example.org,19,Poland,tester
```
