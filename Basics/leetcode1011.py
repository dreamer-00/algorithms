def can_ship(weights, days, capacity):
    current_load=0
    days_used=1
    for weight in weights:
        if current_load+weight<=capacity:
            current_load+=weight
        else:
            days_used+=1
            current_load=weight
    return days_used<=days

def ship_capacity(weights, days):
    left=max(weights)
    right=sum(weights)
    answer=right
    while left<=right:
        mid=(left+right)//2
        if can_ship(weights, days, mid):
            right=mid-1
            answer=mid
        else:
            left=mid+1
    return answer


#Tests
weights = [1, 2, 3, 4, 5, 6, 7, 8, 9, 11]
days = 5
print(ship_capacity(weights, days))