import numpy as np 
import csv
deliver=np.genfromtxt("deliveries.csv",delimiter=",",skip_header=1,dtype=None,encoding="utf-8",missing_values="",filling_values=np.nan)
match=open("matches.csv","r")
matchreader=csv.reader(match)
matchlist=list(matchreader)
matcharray=np.array(matchlist)
matchid=deliver['f0']
battingteam=deliver['f2']
batter=deliver['f6']
bowler=deliver['f7']
batsmanruns=deliver['f9']
over=deliver['f4']
balls=deliver['f5']
unique_matches=np.unique(matchid)
runspermatch=[]
for match_id in unique_matches:
    total_runs=np.sum(batsmanruns[match_id==matchid])
    runspermatch.append((match_id,total_runs))
runspermatch_array=np.array(runspermatch)
print("MatchId Runs")
for i in range(10):
    print(runspermatch_array[i][0],"\t",runspermatch_array[i][1])
unique_batsman = np.unique(batter)
runsscoredbyeachbatsman = []
for batter_i in unique_batsman:
    runs = np.sum(batsmanruns[batter == batter_i])
    runsscoredbyeachbatsman.append((batter_i, runs))
runsscoredbyeachbatsman_array = np.array(runsscoredbyeachbatsman)
runs_column = runsscoredbyeachbatsman_array[:, 1].astype(int)
sorted_index = np.argsort(runs_column)[::-1]
top5 = runsscoredbyeachbatsman_array[sorted_index][:5]
print("\n")
i=1
print("Batsman \tRuns")
for row in top5:
    print(i,"]",row[0],"\t",row[1])
strikeratebatsman=[]
for batter_i in unique_batsman:
    noofballs=np.sum(batter == batter_i)
    runs = np.sum(batsmanruns[batter == batter_i])
    sk=(runs/noofballs)*100
    strikeratebatsman.append((batter_i,sk))
strikeratebatsman_array=np.array(strikeratebatsman)
print("\n")
print("Batsman \tStrike Rate")
for i in range(10):
    print(strikeratebatsman_array[i][0],"\t",strikeratebatsman_array[i][1])
economyratebowler = []
unique_bowler = np.unique(bowler)
for bowler_i in unique_bowler:
    runs_conceded = np.sum(batsmanruns[bowler == bowler_i])
    balls_bowled = np.sum(bowler == bowler_i)
    overs_bowled = balls_bowled / 6
    if overs_bowled > 0:
        economy = runs_conceded / overs_bowled
    else:
        economy = 0
    economyratebowler.append((bowler_i, economy))
economyratebowler_array = np.array(economyratebowler)
print("Bowler\tEconomy")
for i in range(10):
    print(economyratebowler_array[i][0],"\t",economyratebowler_array[i][1])
overs_range = np.arange(1, 21)
# Compute average runs per over
avg_runs_per_over = np.array([
    np.mean(batsmanruns[over == ov])
    for ov in overs_range
])
print(avg_runs_per_over)    

# Task 6: Boundary Analysis
print("\n" + "="*50)
print("BOUNDARY ANALYSIS")
print("="*50)

batsmanruns_int = batsmanruns.astype(int)
fours_count = np.sum(batsmanruns_int == 4)
sixes_count = np.sum(batsmanruns_int == 6)
total_boundaries = fours_count + sixes_count

print(f"\nTotal Fours: {fours_count}")
print(f"Total Sixes: {sixes_count}")
print(f"Total Boundaries: {total_boundaries}")

# Count boundaries per batting team
unique_teams = np.unique(battingteam)
team_boundaries = []

for team in unique_teams:
    team_mask = battingteam == team
    team_fours = np.sum(batsmanruns_int[team_mask] == 4)
    team_sixes = np.sum(batsmanruns_int[team_mask] == 6)
    team_total_boundaries = team_fours + team_sixes
    team_boundaries.append((team, team_fours, team_sixes, team_total_boundaries))

team_boundaries_array = np.array(team_boundaries)

print("\nBoundaries by Team:")
print("Team\t\t\tFours\tSixes\tTotal Boundaries")
for row in team_boundaries_array:
    print(f"{row[0]:<20}\t{int(row[1])}\t{int(row[2])}\t{int(row[3])}")

# Find team with most boundaries
max_boundaries_idx = np.argmax(team_boundaries_array[:, 3].astype(int))
team_most_boundaries = team_boundaries_array[max_boundaries_idx]

print(f"\nTeam with Most Boundaries: {team_most_boundaries[0]}")
print(f"  - Fours: {int(team_most_boundaries[1])}")
print(f"  - Sixes: {int(team_most_boundaries[2])}")
print(f"  - Total: {int(team_most_boundaries[3])}")

# Task 7: Death Overs Analysis (Overs 16-20)
print("\n" + "="*50)
print("DEATH OVERS ANALYSIS (OVERS 16-20)")
print("="*50)

over_int = over.astype(int)
batsmanruns_int = batsmanruns.astype(int)

death_overs_mask = (over_int >= 16) & (over_int <= 20)
death_overs_runs = batsmanruns_int[death_overs_mask]

total_runs_death_overs = np.sum(death_overs_runs)
print(f"\nTotal Runs in Overs 16-20: {total_runs_death_overs}")

death_overs_teams = battingteam[death_overs_mask]
unique_death_teams = np.unique(death_overs_teams)
team_death_overs = []

for team in unique_death_teams:
    team_death_mask = (death_overs_teams == team)
    team_death_runs = np.sum(death_overs_runs[team_death_mask])
    team_death_overs.append((team, team_death_runs))

team_death_overs_array = np.array(team_death_overs)

death_runs_column = team_death_overs_array[:, 1].astype(int)
sorted_death_idx = np.argsort(death_runs_column)[::-1]
team_death_overs_sorted = team_death_overs_array[sorted_death_idx]

print("\nRuns by Team in Death Overs (16-20):")
print("Team\t\t\tRuns")
for row in team_death_overs_sorted:
    print(f"{row[0]:<20}\t{int(row[1])}")

team_highest_death = team_death_overs_sorted[0]
print(f"\nTeam with Highest Runs in Death Overs: {team_highest_death[0]}")
print(f"  - Runs Scored: {int(team_highest_death[1])}")

print("\n" + "="*50)
print("HIGHEST SCORING MATCH")
print("="*50)

runs_column = runspermatch_array[:, 1].astype(int)
max_runs_idx = np.argmax(runs_column)
highest_scoring_match = runspermatch_array[max_runs_idx]

match_id_highest = highest_scoring_match[0]
total_runs_highest = int(highest_scoring_match[1])

print(f"\nMatch with Highest Total Runs:")
print(f"  - Match ID: {match_id_highest}")
print(f"  - Total Runs: {total_runs_highest}")

sorted_matches_idx = np.argsort(runs_column)[::-1]
top_5_matches = runspermatch_array[sorted_matches_idx][:5]

print("\nTop 5 Highest Scoring Matches:")
print("Rank\tMatch ID\tTotal Runs")
for i, row in enumerate(top_5_matches, 1):
    print(f"{i}\t{row[0]}\t\t{int(row[1])}")

print("\n" + "="*50)
print("MATCH WINNER APPROXIMATION")
print("="*50)

matchid_int = matchid.astype(int)
batsmanruns_int = batsmanruns.astype(int)

match_winners = []

for match_id_i in unique_matches:
    match_mask = matchid_int == int(match_id_i)
    match_teams = battingteam[match_mask]
    match_runs = batsmanruns_int[match_mask]
    
    unique_teams_in_match = np.unique(match_teams)
    
    if len(unique_teams_in_match) == 2:
        team1 = unique_teams_in_match[0]
        team2 = unique_teams_in_match[1]
        
        team1_mask = match_teams == team1
        team2_mask = match_teams == team2
        
        team1_runs = np.sum(match_runs[team1_mask])
        team2_runs = np.sum(match_runs[team2_mask])
        
        # Determine winner
        if team1_runs > team2_runs:
            winner = team1
            margin = team1_runs - team2_runs
        elif team2_runs > team1_runs:
            winner = team2
            margin = team2_runs - team1_runs
        else:
            winner = "Tie"
            margin = 0
        
        match_winners.append((int(match_id_i), team1, team1_runs, team2, team2_runs, winner, margin))

match_winners_array = np.array(match_winners)

print("\nMatch Winners (First 10 Matches):")
print("Match ID\tTeam 1\t\t\tRuns 1\t\tTeam 2\t\t\tRuns 2\t\tWinner\t\t\tMargin")
print("-" * 130)

for row in match_winners_array[:10]:
    match_id_val = int(row[0])
    team1_val = row[1]
    team1_runs_val = int(row[2])
    team2_val = row[3]
    team2_runs_val = int(row[4])
    winner_val = row[5]
    margin_val = int(row[6])
    
    print(f"{match_id_val}\t\t{team1_val:<20}\t{team1_runs_val}\t\t{team2_val:<20}\t{team2_runs_val}\t\t{winner_val:<20}\t{margin_val}")

# Task 10: Toss Impact Analysis
print("\n" + "="*50)
print("TOSS IMPACT ANALYSIS")
print("="*50)

# Extract match data from matches.csv
match_ids_match_file = matcharray[1:, 0].astype(int)  # Skip header
team1_teams = matcharray[1:, 7]
team2_teams = matcharray[1:, 8]
toss_winners = matcharray[1:, 9]

# Create a dictionary for quick lookup of toss winner for each match
toss_winner_dict = {}
for i, match_id_val in enumerate(match_ids_match_file):
    if match_id_val not in toss_winner_dict:
        toss_winner_dict[match_id_val] = toss_winners[i]

# Perform manual join: combine data from deliveries and matches
toss_impact_results = []

for match_id_i in unique_matches:
    match_id_i_int = int(match_id_i)
    
    # Get toss winner for this match
    if match_id_i_int not in toss_winner_dict:
        continue
    
    toss_winner_team = toss_winner_dict[match_id_i_int]
    
    # Get match mask from deliveries
    match_mask = matchid_int == match_id_i_int
    match_teams = battingteam[match_mask]
    match_runs = batsmanruns_int[match_mask]
    
    unique_teams_in_match = np.unique(match_teams)
    
    if len(unique_teams_in_match) == 2:
        team_a = unique_teams_in_match[0]
        team_b = unique_teams_in_match[1]
        
        team_a_mask = match_teams == team_a
        team_b_mask = match_teams == team_b
        
        team_a_runs = np.sum(match_runs[team_a_mask])
        team_b_runs = np.sum(match_runs[team_b_mask])
        
        # Determine if toss winner scored more
        if toss_winner_team == team_a:
            toss_winner_runs = team_a_runs
            opponent_runs = team_b_runs
            opponent_team = team_b
        elif toss_winner_team == team_b:
            toss_winner_runs = team_b_runs
            opponent_runs = team_a_runs
            opponent_team = team_a
        else:
            continue  # Toss winner team not found in deliveries
        
        toss_won = 1 if toss_winner_runs > opponent_runs else 0
        toss_impact_results.append((match_id_i_int, toss_winner_team, toss_winner_runs, 
                                     opponent_team, opponent_runs, toss_won))

toss_impact_array = np.array(toss_impact_results)

print("\nToss Impact (First 15 Matches):")
print("Match ID\tToss Winner\t\tToss W. Runs\tOpponent\t\tOpp. Runs\tToss Winner Scored More")
print("-" * 130)

for row in toss_impact_array[:15]:
    match_id_val = int(row[0])
    toss_winner_val = row[1]
    toss_winner_runs_val = int(row[2])
    opponent_val = row[3]
    opponent_runs_val = int(row[4])
    toss_won_val = "Yes" if int(row[5]) == 1 else "No"
    
    print(f"{match_id_val}\t\t{toss_winner_val:<20}\t{toss_winner_runs_val}\t\t{opponent_val:<20}\t{opponent_runs_val}\t\t{toss_won_val}")

# Calculate toss impact statistics
toss_won_count = np.sum(toss_impact_array[:, 5].astype(int))
total_matches_with_toss = len(toss_impact_array)
toss_impact_percentage = (toss_won_count / total_matches_with_toss) * 100

avg_runs_toss_winner = np.mean(toss_impact_array[:, 2].astype(int))
avg_runs_opponent = np.mean(toss_impact_array[:, 4].astype(int))

print("\nToss Impact Summary:")
print(f"Total Matches Analyzed: {total_matches_with_toss}")
print(f"Matches where Toss Winner scored more: {int(toss_won_count)}")
print(f"Toss Impact Percentage (wins scoring more): {toss_impact_percentage:.2f}%")
print(f"\nAverage runs by Toss Winner: {avg_runs_toss_winner:.2f}")
print(f"Average runs by Opponent: {avg_runs_opponent:.2f}")
print(f"Average Difference: {avg_runs_toss_winner - avg_runs_opponent:.2f}")

if avg_runs_toss_winner > avg_runs_opponent:
    print("\n✓ Toss winners DO tend to score more runs on average")
else:
    print("\n✗ Toss winners DO NOT score more runs on average than opponents")

# Task 11: Match Scorecard Generation
print("\n" + "="*50)
print("MATCH SCORECARD GENERATION")
print("="*50)

# Generate scorecards using NumPy grouping and aggregation
match_scorecards = []

for match_id_i in unique_matches:
    match_id_i_int = int(match_id_i)
    
    # Get mask for this match
    match_mask = matchid_int == match_id_i_int
    match_teams = battingteam[match_mask]
    match_runs = batsmanruns_int[match_mask]
    
    # Get unique teams in this match
    unique_teams_in_match = np.unique(match_teams)
    
    if len(unique_teams_in_match) == 2:
        # Create pairs of (team, runs) for each team
        team_scores = []
        
        for team in unique_teams_in_match:
            team_mask = match_teams == team
            team_total_runs = np.sum(match_runs[team_mask])
            team_scores.append((team, team_total_runs))
        
        # Sort teams for consistent ordering (alphabetically)
        team_scores.sort(key=lambda x: str(x[0]))
        
        match_scorecards.append((match_id_i_int, team_scores[0], team_scores[1]))

# Display scorecards in structured format
print("\nMATCH SCORECARDS (All Matches):\n")

for i, (match_id_val, team_a, team_b) in enumerate(match_scorecards, 1):
    team_a_name, team_a_runs = team_a
    team_b_name, team_b_runs = team_b
    
    print(f"Match {match_id_val}:")
    print(f"  {team_a_name}: {int(team_a_runs)} runs")
    print(f"  {team_b_name}: {int(team_b_runs)} runs")
    print()

# Summary statistics
print("\nScorecard Summary:")
print(f"Total Matches with Scorecards: {len(match_scorecards)}")

# Find highest and lowest scoring matches
scorecard_array = np.array([(match[0], match[1][1], match[2][1]) for match in match_scorecards])
total_runs_per_match = scorecard_array[:, 1].astype(int) + scorecard_array[:, 2].astype(int)

max_total_runs_idx = np.argmax(total_runs_per_match)
min_total_runs_idx = np.argmin(total_runs_per_match)

highest_scoring = match_scorecards[max_total_runs_idx]
lowest_scoring = match_scorecards[min_total_runs_idx]

print(f"\nHighest Total Runs in a Match:")
print(f"  Match ID: {highest_scoring[0]}")
print(f"  {highest_scoring[1][0]}: {int(highest_scoring[1][1])} runs")
print(f"  {highest_scoring[2][0]}: {int(highest_scoring[2][1])} runs")
print(f"  Total: {int(highest_scoring[1][1]) + int(highest_scoring[2][1])} runs")

print(f"\nLowest Total Runs in a Match:")
print(f"  Match ID: {lowest_scoring[0]}")
print(f"  {lowest_scoring[1][0]}: {int(lowest_scoring[1][1])} runs")
print(f"  {lowest_scoring[2][0]}: {int(lowest_scoring[2][1])} runs")
print(f"  Total: {int(lowest_scoring[1][1]) + int(lowest_scoring[2][1])} runs")

print(f"\nAverage Total Runs per Match: {np.mean(total_runs_per_match):.2f}")



