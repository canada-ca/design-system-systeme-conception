# Accessibility

([Français](#accessibilité))

Accessibility is a core priority for this project. We want everyone, including people with disabilities and people who use assistive technology, to be able to read, navigate, and contribute to this site.

This document explains our accessibility commitment, what we expect from contributors, and how to report an accessibility barrier. It follows the [Canada.ca accessibility reporting template](https://design.canada.ca/recommended-templates/accessibility.html) and the [Accessible Canada Regulations guidance](https://www.canada.ca/en/employment-social-development/programs/accessible-canada-regulations-guidance.html).

## Priorities

* **Accessibility target:** We work toward [WCAG 2.2 Level AA](https://www.w3.org/TR/WCAG22/). This target guides our work. It is not a claim of verified conformance.
* **Keyboard support:** Every interactive element works with a keyboard alone. It has a visible focus indicator and a logical tab order.
* **Screen reader support:** Content uses semantic HTML and a logical heading order. People can navigate it with VoiceOver, NVDA, JAWS, and similar tools.
* **Readable content:** We use plain language, descriptive link text, enough color contrast, real lists, and meaningful alternative text.
* **Language:** Each page declares its language in code. Assistive technology can then pronounce the text correctly. English and French pages have the same quality and the same features.

## Contributor expectations

If you contribute content or code, follow these rules so that accessibility does not get worse.

* **Testing**
  * For interface changes, test with an automated tool, for example [axe DevTools](https://www.deque.com/axe/devtools/).
  * Do one keyboard-only pass on any change to interactive elements. The tab order is logical. The focus indicator is always visible. Every action works with the keyboard. No keyboard trap exists.
  * Check new components and large content changes with a screen reader. Headings and landmarks work. Controls have clear labels. Dynamic updates are announced. The reading order is logical.
* **Documentation and content**
  * Use a logical heading order. Do not skip levels.
  * Use real list elements and real heading elements.
  * Use unique, descriptive link text. Do not use "click here" or "read more".
  * Give images meaningful alternative text. Use the [W3C alt decision tree](https://www.w3.org/WAI/tutorials/images/decision-tree/).
  * Put a text alternative near each complex image or diagram.
  * Give tables column and row headers.
  * Give videos captions and a transcript.
  * Do not use color as the only way to give meaning.
  * Make content reflow without loss of information at 200% zoom and at narrow widths.
* **Checks on pull requests**
  * A pull request can be blocked if it adds an accessibility problem that our checks find.
  * Fix the problem, or explain in the pull request why it cannot be fixed.

## Accessibility feedback process

Your feedback helps us find and remove barriers. You can give feedback about this site, about our accessibility practices, or about any other accessibility matter.

### How to give feedback

* Open an [issue](https://github.com/canada-ca/design-system-systeme-conception/issues/new) on this repository.
* Send an email to the Canada.ca Experience Office at [dsd.ceo-bec.dsn@servicecanada.gc.ca](mailto:dsd.ceo-bec.dsn@servicecanada.gc.ca).

When you can, tell us:

* what you tried to do and what went wrong
* the page address
* the steps to repeat the problem
* your operating system, browser, and assistive technology, with versions
* a screenshot or recording, if you want to share one

You do not need to tell us about a disability or give any personal information.

### Give feedback without your name

* Do not give your name or any other information that identifies you, such as your email address or phone number.
* A public issue shows your GitHub account name. If you want to stay anonymous, do not use an issue. Send your feedback by email from an address that does not identify you.
* If you want an answer, you must give us a way to reach you.

### If you want an answer

We answer in the same way that you contacted us. We acknowledge your feedback within 5 business days. Some problems take longer to solve. When that happens, we tell you what we are doing.

### What we do with your feedback

* We look for trends and patterns in the feedback. We do not name people in our reports.
* We connect feedback to a person only when that person asks for a personal answer.
* We use the feedback to improve this site and our practices.

### Severity

Maintainers assign or confirm the severity during triage. You do not need to choose one.

* **Critical:** You cannot do a core task. For example, you cannot read an article at all.
* **Serious:** You have significant difficulty, but a workaround exists.
* **Moderate:** The experience is annoying or inconsistent.
* **Minor:** The issue has little effect on usability.

### How we respond

* We acknowledge your report promptly, with respect. We treat reports as expert advice, not as complaints.
* We explain the next steps, known limits, and related dependencies.
* We give a workaround while we work on the fix, when we can.
* We tell you when the status or the target date changes.
* We can ask you to confirm that a fix removes the barrier before we close the issue.
* We thank you for helping us.

### Resolution targets

After triage, each issue gets a severity, an owner, and a target date. The targets start when the issue is opened.

* **Critical:** 30 days
* **Serious:** 60 days
* **Moderate:** 90 days
* **Minor:** 90 days

If we cannot meet a target, we explain the delay, give a workaround, and give a new target date.

### Request an alternate format

You can ask for this document in another format, such as print, large print, braille, audio, or an electronic format that works with assistive technology. Send your request to the Canada.ca Experience Office at [dsd.ceo-bec.dsn@servicecanada.gc.ca](mailto:dsd.ceo-bec.dsn@servicecanada.gc.ca).

## Ownership and maintenance

The project maintainers own accessibility. They:

* triage accessibility reports
* track accessibility work and known barriers
* share status updates and report unresolved risks to the project leads
* keep this document current

## Supported environments

This site is static HTML. It is intended to work on:

* **Desktop web:** the latest two versions of Chrome, Edge, Firefox, and Safari
* **Mobile web:** the latest two versions of Mobile Safari and Chrome on Android
* **Assistive technology:** VoiceOver (macOS and iOS), NVDA (Windows), JAWS (Windows), and TalkBack (Android)

We have not evaluated every combination. Embedded third-party content works on a best-effort basis.

## Known limitations

* Some older blog posts may not meet every guideline. For example, some images can lack alternative text, and some links can lack descriptive text. We fix these as we update content.
* Embedded third-party content, such as videos and external images, can lack captions or transcripts.

If you find a barrier that is not on this list, please tell us.

## Suggest improvements

Accessibility is an ongoing practice. To suggest an improvement to this document or to our practices, open an issue or a pull request. To report a barrier, use the feedback process above.

---

([English](#accessibility))

## Accessibilité

L'accessibilité est une priorité fondamentale de ce projet. Nous voulons que tout le monde, y compris les personnes en situation de handicap et les personnes qui utilisent une technologie d'assistance, puisse lire ce site, y naviguer et y contribuer.

Ce document explique notre engagement en matière d'accessibilité, nos attentes envers les contributeurs et la façon de signaler un obstacle à l'accessibilité. Il suit le [gabarit de rapport sur l'accessibilité de Canada.ca](https://conception.canada.ca/modeles-recommandes/accessibilite.html) et les [lignes directrices sur le Règlement canadien sur l'accessibilité](https://www.canada.ca/fr/emploi-developpement-social/programmes/directives-reglements-canadien-accessibilite.html).

### Priorités

* **Cible d'accessibilité :** Nous visons le [niveau AA des WCAG 2.2](https://www.w3.org/TR/WCAG22/). Cette cible guide notre travail. Elle ne constitue pas une déclaration de conformité vérifiée.
* **Prise en charge du clavier :** Chaque élément interactif fonctionne avec le clavier seul. Il a un indicateur de focus visible et un ordre de tabulation logique.
* **Prise en charge des lecteurs d'écran :** Le contenu utilise du HTML sémantique et un ordre logique des titres. Les personnes peuvent y naviguer avec VoiceOver, NVDA, JAWS et des outils semblables.
* **Contenu lisible :** Nous utilisons un langage clair, des textes de lien descriptifs, un contraste de couleurs suffisant, de vraies listes et des textes de remplacement utiles.
* **Langue :** Chaque page déclare sa langue dans le code. La technologie d'assistance peut ainsi prononcer le texte correctement. Les pages en français et en anglais ont la même qualité et les mêmes fonctions.

### Attentes envers les contributeurs

Si vous contribuez du contenu ou du code, suivez ces règles pour ne pas réduire l'accessibilité.

* **Tests**
  * Pour les changements d'interface, faites un test avec un outil automatisé, par exemple [axe DevTools](https://www.deque.com/axe/devtools/).
  * Faites un essai au clavier seul pour tout changement touchant des éléments interactifs. L'ordre de tabulation est logique. L'indicateur de focus est toujours visible. Chaque action fonctionne au clavier. Il n'y a aucun piège au clavier.
  * Vérifiez les nouveaux composants et les changements de contenu importants avec un lecteur d'écran. Les titres et les repères fonctionnent. Les contrôles ont des étiquettes claires. Les mises à jour dynamiques sont annoncées. L'ordre de lecture est logique.
* **Documentation et contenu**
  * Utilisez un ordre logique des titres. Ne sautez aucun niveau.
  * Utilisez de vrais éléments de liste et de vrais éléments de titre.
  * Utilisez des textes de lien uniques et descriptifs. N'utilisez pas « cliquez ici » ni « en savoir plus ».
  * Donnez aux images un texte de remplacement utile. Utilisez l'[arbre de décision des textes alternatifs du W3C](https://www.w3.org/WAI/tutorials/images/decision-tree/) (en anglais).
  * Placez une solution de rechange textuelle près de chaque image ou schéma complexe.
  * Donnez aux tableaux des en-têtes de colonne et de ligne.
  * Donnez aux vidéos des sous-titres et une transcription.
  * N'utilisez pas la couleur comme seul moyen de transmettre un sens.
  * Faites en sorte que le contenu se réorganise sans perte d'information à un zoom de 200 % et dans les fenêtres étroites.
* **Vérifications des demandes de tirage**
  * Une demande de tirage peut être bloquée si elle ajoute un problème d'accessibilité que nos vérifications détectent.
  * Corrigez le problème, ou expliquez dans la demande de tirage pourquoi il ne peut pas être corrigé.

### Processus de rétroaction sur l'accessibilité

Vos commentaires nous aident à repérer et à éliminer les obstacles. Vous pouvez commenter ce site, nos pratiques en matière d'accessibilité ou toute autre question d'accessibilité.

#### Comment donner votre rétroaction

* Ouvrez un [enjeu](https://github.com/canada-ca/design-system-systeme-conception/issues/new) sur ce dépôt.
* Envoyez un courriel au Bureau de l'expérience Canada.ca à l'adresse [dsd.ceo-bec.dsn@servicecanada.gc.ca](mailto:dsd.ceo-bec.dsn@servicecanada.gc.ca).

Quand vous le pouvez, indiquez :

* ce que vous avez essayé de faire et ce qui n'a pas fonctionné
* l'adresse de la page
* les étapes pour reproduire le problème
* votre système d'exploitation, votre navigateur et votre technologie d'assistance, avec les versions
* une capture d'écran ou un enregistrement, si vous souhaitez en partager un

Vous n'avez pas à nous parler d'un handicap ni à fournir des renseignements personnels.

#### Donner une rétroaction sans votre nom

* N'indiquez pas votre nom ni aucun autre renseignement qui vous identifie, comme votre adresse courriel ou votre numéro de téléphone.
* Un enjeu public affiche le nom de votre compte GitHub. Si vous voulez rester anonyme, n'utilisez pas d'enjeu. Envoyez votre rétroaction par courriel, à partir d'une adresse qui ne vous identifie pas.
* Si vous voulez une réponse, vous devez nous donner un moyen de vous joindre.

#### Si vous voulez une réponse

Nous répondons de la même façon que vous nous avez joints. Nous accusons réception de votre rétroaction dans un délai de 5 jours ouvrables. Certains problèmes prennent plus de temps à résoudre. Dans ce cas, nous vous disons ce que nous faisons.

#### Ce que nous faisons de votre rétroaction

* Nous cherchons des tendances et des régularités dans la rétroaction. Nous ne nommons pas les personnes dans nos rapports.
* Nous associons une rétroaction à une personne seulement lorsque cette personne demande une réponse personnelle.
* Nous utilisons la rétroaction pour améliorer ce site et nos pratiques.

#### Gravité

Les responsables attribuent ou confirment la gravité pendant le triage. Vous n'avez pas à en choisir une.

* **Critique :** Vous ne pouvez pas accomplir une tâche essentielle. Par exemple, vous ne pouvez pas lire un article du tout.
* **Grave :** Vous avez une difficulté importante, mais une solution de contournement existe.
* **Modérée :** L'expérience est irritante ou incohérente.
* **Mineure :** Le problème a peu d'effet sur la facilité d'utilisation.

#### Notre façon de répondre

* Nous accusons réception de votre signalement rapidement et avec respect. Nous traitons les signalements comme des conseils d'experts, non comme des plaintes.
* Nous expliquons les prochaines étapes, les limites connues et les dépendances liées.
* Nous proposons une solution de contournement pendant que nous travaillons à la correction, lorsque nous le pouvons.
* Nous vous informons lorsque l'état ou la date cible change.
* Nous pouvons vous demander de confirmer qu'une correction élimine l'obstacle avant de fermer l'enjeu.
* Nous vous remercions de nous aider.

#### Cibles de résolution

Après le triage, chaque enjeu reçoit une gravité, un responsable et une date cible. Les cibles commencent au moment où l'enjeu est ouvert.

* **Critique :** 30 jours
* **Grave :** 60 jours
* **Modérée :** 90 jours
* **Mineure :** 90 jours

Si nous ne pouvons pas respecter une cible, nous expliquons le retard, proposons une solution de contournement et donnons une nouvelle date cible.

#### Demander un autre format

Vous pouvez demander ce document dans un autre format, par exemple imprimé, en gros caractères, en braille, en version audio ou en format électronique compatible avec la technologie d'assistance. Envoyez votre demande au Bureau de l'expérience Canada.ca à l'adresse [dsd.ceo-bec.dsn@servicecanada.gc.ca](mailto:dsd.ceo-bec.dsn@servicecanada.gc.ca).

### Responsabilité et maintenance

Les responsables du projet assument la responsabilité de l'accessibilité. Ils :

* font le triage des signalements d'accessibilité
* suivent le travail d'accessibilité et les obstacles connus
* communiquent l'état d'avancement et signalent les risques non résolus aux dirigeants du projet
* tiennent ce document à jour

### Environnements pris en charge

Ce site est du HTML statique. Il est conçu pour fonctionner avec :

* **Web sur ordinateur :** les deux dernières versions de Chrome, Edge, Firefox et Safari
* **Web mobile :** les deux dernières versions de Mobile Safari et de Chrome sur Android
* **Technologie d'assistance :** VoiceOver (macOS et iOS), NVDA (Windows), JAWS (Windows) et TalkBack (Android)

Nous n'avons pas évalué toutes les combinaisons. Le contenu tiers intégré fonctionne dans la mesure du possible.

### Limites connues

* Certains anciens billets de blogue peuvent ne pas respecter toutes les lignes directrices. Par exemple, certaines images peuvent n'avoir aucun texte de remplacement, et certains liens peuvent ne pas avoir de texte descriptif. Nous corrigeons ces problèmes en mettant le contenu à jour.
* Le contenu tiers intégré, comme les vidéos et les images externes, peut ne pas avoir de sous-titres ni de transcription.

Si vous trouvez un obstacle qui ne figure pas dans cette liste, dites-le-nous.

### Proposer des améliorations

L'accessibilité est une pratique continue. Pour proposer une amélioration de ce document ou de nos pratiques, ouvrez un enjeu ou une demande de tirage. Pour signaler un obstacle, utilisez le processus de rétroaction ci-dessus.
