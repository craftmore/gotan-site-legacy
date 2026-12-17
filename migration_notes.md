# go-tan migration notes

### wagtailtrans related models

| pages          | models     |
| -------------- | ---------- |
| ProductPage    | FooterMenu |
| SearchPage     |            |
| HomePage       |            |
| ArticlePage    |            |
| StoryPage      |            |
| PortalPage     |            |
| TimelinePage   |            |
| RecipeOverview |            |
| RecipeDetail   |            |

### migration steps

- [x] [step 1](https://git.lukkien.com/hendrix-genetics/website/-/commit/c67faf16a7c857e1689316a8bd6bbf10d7858ba6)

- [x] [step 2](https://git.lukkien.com/hendrix-genetics/website/-/commit/6bb53b99e0604b410d4de5ac18e8e1085b75eb89)

- [x] [step 3](https://git.lukkien.com/hendrix-genetics/website/-/commit/dc465aed40e33b59d2cb5ceb3720d9bc02ca8f90)

- [x] [step 4](https://git.lukkien.com/hendrix-genetics/website/-/commit/c37ba019f2104aca0727a380711f816394b56ca3)

- [x] [step 5](https://git.lukkien.com/hendrix-genetics/website/-/commit/ab15ef5836810d4005ec88dfdd3d72c8ad1afbc0)

- [x] [step 6](https://git.lukkien.com/hendrix-genetics/website/-/commit/ecf3082d1eae02094f3ca49434eae9721533514d)

- [x] [step 7](https://git.lukkien.com/hendrix-genetics/website/-/commit/af804641eadf501740f82e4d240ce227daa5bf29)

- [x] [step 8](https://git.lukkien.com/hendrix-genetics/website/-/commit/d053d24689bd819f8427a38ee241975aa580fd0f)

- [x] [step 9](https://git.lukkien.com/hendrix-genetics/website/-/commit/ce2bada5a854e920ef16bfc59f82baf86d00f522)

### additional migration notes

#### step 2

- model changes

- makemigrations (update migration to allow null for new page_ptr)

- AppPageMixin dependant migration breaks, had to disable the call to get_url_parts_temporarily

- manually set site root page to one of the home pages (simpler for singlesite projects)

### dry run 29-03

- import dump locally

- step 1 migrate

- step 2 migrate (temp. disable get_urls)

- step 3 migrate

- step 4 migrate

- step 5

- step 6 migrate

- step 7 migrate

- step 8 migrate

- step 9

- checkout the production commit and run last migrate

- update site object to point to homepage

### API issues

- CMS frontend breaks because root page doesn't have ID 1. This should be fixed through SQL

```sql
update wagtailcore_page set id=1 where id=3;
```
