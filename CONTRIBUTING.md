# Contributing

([Français](#comment-contribuer))

Thank you for helping with the Design System and Système de conception site. Every kind of help counts: fix a typo, report a bug, improve a page, or write code.

## How to report a bug

1. Check the [open issues](https://github.com/canada-ca/design-system-systeme-conception/issues) first. Your bug may already be there.
2. If it is not there, [open a new issue](https://github.com/canada-ca/design-system-systeme-conception/issues/new).
3. Describe the problem, the page address, the steps to repeat it, what you expected, and what happened.
4. Add your browser and operating system. Add your assistive technology if you use one.
5. Report one bug in each issue.

### Security

**Do not post any security issue on the public repository.** See [SECURITY.md](SECURITY.md).

### Accessibility

To report an accessibility barrier, see [ACCESSIBILITY.md](ACCESSIBILITY.md).

## How to suggest a change

[Open an issue](https://github.com/canada-ca/design-system-systeme-conception/issues/new) that explains the change, why it helps, and how it should work. Discuss large changes in the issue before you write them.

## How to propose a change

1. [Fork](https://github.com/canada-ca/design-system-systeme-conception/fork) the repository and clone your fork. If you have write access, clone the repository.
2. Create a branch from `main`. Start the branch name with a prefix:
   * `content/YYYYMM-short-name` for content changes
   * `feat/YYYYMM-short-name` for features and tooling
   * `hotfix/YYYYMM-short-name` for urgent fixes
3. Make one change in each pull request. Do not change files that are not part of your change.
4. Build the site on your computer (see "Build the site locally").
5. Push your branch and open a pull request against `main`.
6. Write a clear title and a short description. Add a link to the French or English equivalent when you change one language only.
7. Wait for the review. A branch with one of the prefixes above gets a preview of both languages. Check the preview before you ask for a review.

Rules for every change:

* Keep English and French content in step. Change both languages in the same pull request, or say why you changed only one.
* Write plain language. Use a logical heading order, descriptive link text, and meaningful alternative text for images.
* Use [a good commit message](https://cbea.ms/git-commit/).
* Do not commit built files (`_site/`, `_staging/`), secrets, or files that belong to your computer.

## Build the site locally

1. Install the Ruby version in `.ruby-version`.
2. Run `bundle install`.
3. Run `bundle exec rake build`. The result is in `_site/en/` and `_site/fr/`.

Read the [README](README.md) for the preview and publish workflows.

## Code of conduct

This project follows the [Contributor Covenant Code of Conduct](CODE_OF_CONDUCT.md). By taking part, you agree to uphold it.

## License

By contributing, you agree that your contribution uses the [project license](LICENSE).

## More help

* [Contributing to open source on GitHub](https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-open-source)
* [About pull requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests)
* [GitHub Docs](https://docs.github.com)

---

([English](#contributing))

## Comment contribuer

Merci de contribuer au site Design System et Système de conception. Toute aide compte : corriger une coquille, signaler un bogue, améliorer une page ou écrire du code.

### Comment signaler un bogue

1. Consultez d'abord les [enjeux ouverts](https://github.com/canada-ca/design-system-systeme-conception/issues). Votre bogue y figure peut-être déjà.
2. S'il n'y figure pas, [ouvrez un nouvel enjeu](https://github.com/canada-ca/design-system-systeme-conception/issues/new).
3. Décrivez le problème, l'adresse de la page, les étapes pour le reproduire, ce que vous attendiez et ce qui s'est produit.
4. Indiquez votre navigateur et votre système d'exploitation. Indiquez aussi votre technologie d'assistance, si vous en utilisez une.
5. Signalez un seul bogue par enjeu.

#### Sécurité

**Ne publiez aucun problème de sécurité sur le dépôt public.** Consultez le fichier [SECURITY.md](SECURITY.md).

#### Accessibilité

Pour signaler un obstacle à l'accessibilité, consultez le fichier [ACCESSIBILITY.md](ACCESSIBILITY.md).

### Comment suggérer un changement

[Ouvrez un enjeu](https://github.com/canada-ca/design-system-systeme-conception/issues/new) qui explique le changement, son utilité et son fonctionnement prévu. Discutez des changements importants dans l'enjeu avant de les rédiger.

### Comment proposer un changement

1. [Dupliquez](https://github.com/canada-ca/design-system-systeme-conception/fork) le dépôt (fork) et clonez votre copie. Si vous avez un accès en écriture, clonez le dépôt.
2. Créez une branche à partir de `main`. Commencez le nom de la branche par un préfixe :
   * `content/AAAAMM-nom-court` pour les changements de contenu
   * `feat/AAAAMM-nom-court` pour les fonctionnalités et les outils
   * `hotfix/AAAAMM-nom-court` pour les correctifs urgents
3. Faites un seul changement par demande de tirage (pull request). Ne modifiez pas les fichiers qui ne font pas partie de votre changement.
4. Générez le site sur votre ordinateur (voir « Générer le site localement »).
5. Poussez votre branche et ouvrez une demande de tirage vers `main`.
6. Rédigez un titre clair et une courte description. Ajoutez un lien vers l'équivalent français ou anglais lorsque vous ne modifiez qu'une seule langue.
7. Attendez la révision. Une branche dont le nom commence par l'un des préfixes ci-dessus obtient un aperçu des deux langues. Vérifiez l'aperçu avant de demander une révision.

Règles pour tous les changements :

* Gardez le contenu anglais et français synchronisé. Modifiez les deux langues dans la même demande de tirage, ou expliquez pourquoi vous n'en modifiez qu'une.
* Rédigez en langage clair. Utilisez un ordre logique des titres, des textes de lien descriptifs et des textes de remplacement utiles pour les images.
* Rédigez [un bon message de validation](https://cbea.ms/git-commit/) (commit).
* Ne validez pas les fichiers générés (`_site/`, `_staging/`), les secrets ni les fichiers propres à votre ordinateur.

### Générer le site localement

1. Installez la version de Ruby indiquée dans `.ruby-version`.
2. Exécutez `bundle install`.
3. Exécutez `bundle exec rake build`. Le résultat se trouve dans `_site/en/` et `_site/fr/`.

Lisez le fichier [README](README.md) pour les flux de travail d'aperçu et de publication.

### Code de conduite

Ce projet suit le [Code de conduite du Pacte des contributeurs](CODE_OF_CONDUCT.md). En participant, vous acceptez de le respecter.

### Licence

En contribuant, vous acceptez que votre contribution soit assujettie à la [licence du projet](LICENSE).

### Pour obtenir plus d'aide

* [Contribuer à l'open source sur GitHub](https://docs.github.com/fr/get-started/exploring-projects-on-github/contributing-to-open-source) (en anglais : *Contributing to open source on GitHub*)
* [À propos des demandes de tirage](https://docs.github.com/fr/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests)
* [Documentation GitHub](https://docs.github.com/fr)
