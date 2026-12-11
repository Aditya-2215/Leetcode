# Write your MySQL query statement below
SELECT id,
CASE WHEN p_id IS NULL THEN 'Root'
When id in (
    Select distinct p_id 
    from tree 
    where p_id is not null) 
    then 'Inner'
    else 'Leaf'
END AS type
from tree;