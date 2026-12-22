-- postgres://animal:animal@localhost:5433/animal

select
  *
from
  animal

explain analyse
select
  animal
from
  sighting
where
  location = 'Senegal'

