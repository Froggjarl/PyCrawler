import random


# Old: loot_table = ['Mana Potion', 'Health Potion', 'Sturdy Sword', 'Sturdy Shield', 'Flashbang', 'Uber Bomb', 'Hermes Slippers']
loot_table = {
    'Mana Potion': 100,
    'Health Potion': 100,
    'Sturdy Sword': 100,
    'Sturdy Shield': 100,
    'Flashbang': 100,
    'Uber Bomb': 75,
    'Hermes Slippers': 10
}

items = list(loot_table.keys())
weights = list(loot_table.values())

def gen_loot(loot_table, player):
    loot = random.choices(items, weights = weights, k = 1)[0]
    
    if loot == 'Mana Potion':
        player['mp'] = 3
        desc = f"{player['name']}'s mana was refilled"
    
    elif loot == 'Health Potion':
        player['current_hp'] = player['max_hp']
        desc = f"{player['name']}'s health was refilled"
    
    elif loot == 'Sturdy Sword':
        if player['min_dmg'] < 7:
            player['min_dmg'] += 1
            desc = f"This sword is sharper than {player['name']}'s old one"
        else:
            player['max_dmg'] += 1
            desc = f"This sword is sharper than {player['name']}'s old one"
    
    elif loot == 'Sturdy Shield':
        player['armour'] += 0.05
        desc = f"{player['name']}'s armour was increased"

    elif loot == 'Flashbang':
        player['act_item'] = 'Flashbang'
        desc = "Maybe this could stun an enemy..."

    elif loot == 'Uber Bomb':
        player['act_item'] = 'Uber Bomb'
        desc = "This looks powerful... maybe a little too powerful..."

    elif loot == 'Hermes Slippers':
        player['speed'] += 1
        desc = f"{player['name']}'s speed was increased"

    return loot, desc
