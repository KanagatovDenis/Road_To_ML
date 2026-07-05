import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)

fandango = pd.read_csv('fandango_scrape.csv')
all_sites = pd.read_csv('all_sites_scores.csv')

# Нарисуйте график scatterplot, показывающий связь между колонками RATING и VOTES
# sns.scatterplot(data=fandango, x='RATING', y='VOTES', color='orange')

# Вычислите корреляцию между колонками
# print(fandango.corr(numeric_only=True))

# Сколько фильмов содержится в наборе данных Fandango, в разбивке по годам?
fandango['YEAR'] = fandango['FILM'].str.split().str[-1].str.strip('()')
# print(fandango['YEAR'].value_counts())

# Визуализируйте количество фильмов в год с помощью графика
# sns.countplot(data=fandango, x='YEAR')

# Какие 10 фильмов получили наибольшее количество голосов (votes)?
# print(fandango.sort_values(by='VOTES', ascending=False).head(10)[['FILM', 'VOTES']])

# Сколько фильмов имеет нулевое количество голосов (votes)?
# print(len(fandango[fandango['VOTES'] == 0]))

# Создайте DataFrame только с теми фильмами, которые имеют голоса (votes) - то есть, удалите те фильмы, у которых нет ни одного голоса.
fandango = fandango[fandango['VOTES'] != 0]

# Создайте график KDE plot (или несколько таких графиков), который отображает распределение отображаемых рейтингов (STARS) и истинных рейтингов на основе голосов пользователей (RATING)
# sns.kdeplot(data=fandango, x='RATING', shade=True, clip=[0, 5])
# sns.kdeplot(data=fandango, x='STARS', shade=True, clip=[0, 5])

# Создайте новую колонку, в которой сохраните разницу между колонками STARS и RATING с помощью обычного вычитания STARS-RATING, а также выполните округление до одной десятичной цифры после запятой
fandango['STARS_DIFF'] = round(fandango['STARS'] - fandango['RATING'], 1)

# Нарисуйте график count plot для отображения того, сколько раз встречается то или иное значение разницы между STAR и RATING
# sns.countplot(data=fandango, x='STARS_DIFF')

# На этом графике мы видим, что один из фильмов имеет разницу в 1 звезду между отображаемым рейтингом и истинным рейтингом! Найдите этот фильм
# print(fandango[['FILM', 'STARS_DIFF']][fandango['STARS_DIFF'] == 1])

# Нарисуйте график scatterplot, изображающий для Rotten Tomatoes связь между рейтингами от критиков и пользовательскими рейтингами
# sns.scatterplot(data=all_sites, x='RottenTomatoes', y='RottenTomatoes_User')

# Создайте новую колонку, в которой сохраните разницу между рейтингом от критиков и пользовательским рейтингом для Rotten Tomatoes. Используйте формулу RottenTomatoes-RottenTomatoes_User
all_sites['Rotten_Diff'] = all_sites['RottenTomatoes'] - all_sites['RottenTomatoes_User']

# Вычислите среднюю абсолютную разницу между рейтингами от критиков и пользовательскими рейтингами для Rotten Tomatoes
# print(all_sites['Rotten_Diff'].abs().mean())

# Нарисуйте график распределения разницы между рейтингами от критиков и пользовательскими рейтингами для Rotten Tomatoes
# sns.histplot(data=all_sites, x='Rotten_Diff', kde=True, bins=20)

# Далее нарисуйте график распределения абсолютных значений разницы между рейтингами от критиков и пользовательскими рейтингами для Rotten Tomatoes
# sns.histplot(data=all_sites, x=all_sites['Rotten_Diff'].abs(), kde=True, bins=20)

# Какие 5 фильмов в среднем были выше всего оценены пользователями, по сравнению с оценками от критиков
# print(all_sites.sort_values(by='Rotten_Diff').head()[['FILM', 'Rotten_Diff']])

# Далее наоборот - отобразите 5 фильмов, которые в среднем были выше всего оценены критиками, по сравнению с оценками от пользователей
# print(all_sites.sort_values(by='Rotten_Diff', ascending=False).head()[['FILM', 'Rotten_Diff']])

# Нарисуйте график scatterplot для сравнения рейтингов Metacritic и Metacritic User
# sns.scatterplot(data=all_sites, x='Metacritic', y='Metacritic_User')

# Нарисуйте график scatterplot для изображения связи между количеством голосов на MetaCritic и количеством голосов на IMDB
# sns.scatterplot(data=all_sites, x='Metacritic_user_vote_count', y='IMDB_user_vote_count')

# Какой фильм получил наибольшее количество голосов на IMDB?
# print(all_sites[['FILM', 'IMDB_user_vote_count']][all_sites['IMDB_user_vote_count'] == all_sites['IMDB_user_vote_count'].max()])

# Какой фильм получил наибольшее количество голосов на Metacritic?
# print(all_sites[['FILM', 'Metacritic_user_vote_count']][all_sites['Metacritic_user_vote_count'] == all_sites['Metacritic_user_vote_count'].max()])

# Объедините таблицу fandango с таблицей all_sites
df = pd.merge(fandango, all_sites, on='FILM')

# Добавьте дополнительные колонки в датафрейм, получившийся после объединения таблиц fandango и all_sites, и запишите в эти колонки нормализованные значения рейтингов от 0 до 5
df['RT_Norm'] = round(df['RottenTomatoes'] / 20.83, 1)
df['RTU_Norm'] = round(df['RottenTomatoes_User'] / 20, 1)
df['Meta_Norm'] = round(df['Metacritic'] / 20, 1)
df['Meta_U_Norm'] = round(df['Metacritic_User'] / 2, 1)
df['IMDB_Norm'] = round(df['IMDB'] / 2, 1)

# Далее создайте DataFrame с названием norm_scores, в котором оставьте только нормализованные рейтинги. Также оставьте колонки STARS и RATING из исходной таблицы fandango
norm_scores = df[['STARS', 'RATING', 'RT_Norm', 'RTU_Norm', 'Meta_Norm', 'Meta_U_Norm', 'IMDB_Norm']]

# Нарисуйте график, сравнивающий распределения нормализованных рейтингов от всех компаний
# sns.kdeplot(data=norm_scores)

# Нарисуйте график KDE plot, сравнивающий распределение рейтингов Rotten Tomatoes от критиков и распределение рейтингов STARS от Fandango
# sns.kdeplot(data=norm_scores[['RT_Norm', 'STARS']])

# Нарисуйте график histplot, сравнивающий все нормализованные рейтинги
# sns.histplot(data=norm_scores)

# Нарисуйте график clustermap для всех нормализованных рейтингов. Обратите внимание на отличия в рейтингах между разными компаниями. Фильмы с высокими рейтингами должны попадать в одни кластеры, а фильмы с низкими рейтингами в другие кластеры.
# sns.clustermap(norm_scores, cmap='magma', col_cluster=False)

# Давайте посмотрим на 10 фильмов с наихудшими рейтингами по версии Rotten Tomatoes Critic - какие это 10 фильмов? Какие нормализованные рейтинги дали этим фильмам другие компании?
fin = df[['FILM', 'RT_Norm', 'RTU_Norm', 'Meta_Norm', 'Meta_U_Norm', 'IMDB_Norm']].sort_values(by='RT_Norm').head(10)

# Визуализируйте распределение рейтингов от всех компаний для 10 фильмов с наихудшими рейтингами
# sns.kdeplot(data=fin)

# plt.show()
