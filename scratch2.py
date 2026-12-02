students = {
    'John': {
        'Math': [85, 90, 78],
        'Physics': [70, 80, 75],
        'Chemistry': [92, 88, 95]
    },
    'Sarah': {
        'Math': [95, 98, 92],
        'Physics': [88, 90, 94],
        'Chemistry': [75, 80, 85]
    },
    'Mike': {
        'Math': [55, 60, 65],
        'Physics': [70, 65, 60],
        'Chemistry': [80, 85, 90]
    }
}


avg = {name:{subject: sum(score)/len(score)  for subject, score in subdict.items() if sum(score)/len(score) >= 80} for name, subdict in students.items() if subdict }


avg2 = {
        name: result
        for name, subdict in students.items()
        if(result :=
           {subject: average
            for subject, score in subdict.items()
            if (average := sum(score)/len(score))>= 80})
        }


# print(avg2)

company = {
    'Engineering': {
        'Alice': {'salary': 75000, 'skills': {'Python', 'C++', 'SQL'}},
        'Bob': {'salary': 55000, 'skills': {'Python', 'Java'}},
        'Charlie': {'salary': 90000, 'skills': {'C++', 'Rust', 'Python'}}
    },
    'Marketing': {
        'David': {'salary': 45000, 'skills': {'SEO', 'Analytics'}},
        'Emma': {'salary': 65000, 'skills': {'SEO', 'Python', 'Analytics'}}
    },
    'Finance': {
        'Frank': {'salary': 80000, 'skills': {'Excel', 'SQL', 'Python'}},
        'Grace': {'salary': 50000, 'skills': {'Excel', 'Accounting'}}
    }
}


know_py = {department: result for department, subdict1 in company.items()
           if(result :=
              {name:employee_data['salary'] for name, employee_data in subdict1.items()
               if('Python' in employee_data['skills']) })
      }

inventory = {
    'Electronics': {
        'Laptop': {'price': 1200, 'sold': 15, 'stock': 8},
        'Phone': {'price': 800, 'sold': 30, 'stock': 0},
        'Tablet': {'price': 400, 'sold': 8, 'stock': 12}
    },
    'Furniture': {
        'Desk': {'price': 300, 'sold': 20, 'stock': 5},
        'Chair': {'price': 100, 'sold': 50, 'stock': 0},
        'Sofa': {'price': 900, 'sold': 4, 'stock': 3}
    },
    'Clothing': {
        'Jacket': {'price': 150, 'sold': 12, 'stock': 20},
        'Shoes': {'price': 120, 'sold': 25, 'stock': 7}
    }
}

totals = {category: result for category, subcat in inventory.items()
          if(result:=
             {product: revenue
              for product, sale_data in subcat.items()
              if(revenue:= sale_data['price'] * sale_data['sold']) and sale_data['stock'] >0 and sale_data['sold'] >=10

              })}



tournament = {
    'Group A': {
        'Alice': {'wins': 5, 'losses': 1, 'points': [10, 15, 20]},
        'Bob': {'wins': 2, 'losses': 4, 'points': [8, 12, 9]},
        'Charlie': {'wins': 4, 'losses': 2, 'points': [18, 20, 17]}
    },
    'Group B': {
        'David': {'wins': 1, 'losses': 5, 'points': [5, 8, 7]},
        'Emma': {'wins': 6, 'losses': 0, 'points': [20, 20, 19]},
        'Frank': {'wins': 3, 'losses': 3, 'points': [12, 14, 13]}
    }
}

avg_stat = {group: result
            for group, players in tournament.items()
            if (result:= {
                player: avg_score for player, player_data in players.items()
                if (avg_score := sum(player_data['points']) /len(player_data['points']))>=15
                and  player_data['wins']>=4
    }
)
}

print(avg_stat)