# Write your MySQL query statement below
(
    select t1.name as results
    from (
        select u.name, count(*) as cnt
        from MovieRating mv
        join Users u
        on mv.user_id = u.user_id
        group by u.name
        order by cnt desc, u.name asc
    ) t1
    limit 1
)
union all
(
    select title as results
    from (
        select mv.movie_id, m.title, avg(rating) as rate
        from MovieRating mv
        join Movies m
        on mv.movie_id = m.movie_id
        where mv.created_at between '2020-02-01' and '2020-02-29'
        group by m.movie_id
        order by rate desc, m.title
    ) t2
    limit 1
);