"""
    File: bball.py
    Author: Abdulaziz Mubarak
    Course: CSC 120, Fall 2024
    Purpose: This program analyzes historical
    win-loss data for a number of teams and 
    computes the win ratio for each team and the
    conferences with the highest average win ratio
"""
class Team:
    """
        This class represents a team with a name, conference and win-loss information

        The team contents is extracted from a file from input.
        The class defines methods that calculate the win ratio for a team and outputs
        the team's information as a string
    """
    def __init__(self, line):
        """
        Initializes the Team object with a name, conf, and wins and losses

           Parameters: 
                line: (str) that has the teamname, conf, wins and losses.

           Returns: 
                None
        """
        # extracts the contents based on the parenthesis
        left = line.rfind("(")
        right = line.rfind(")")
        # gets the team name and conference
        self._name = line[:left].strip()
        self._conf = line[left + 1: right].strip()
        # gets the win-loss records
        win_loss = line[right + 1:].split()
        self._wins = int(win_loss[0])
        self._loss = int(win_loss[1])

    def win_ratio(self):
        """
        Calculates the win ratio of a team

        Parameters: 
            None
        
        Returns: 
            a float win ratio
        """
        return self._wins / (self._wins + self._loss)
    
    def __str__(self):
        """
        Returns a string representation of the team with
        its respective win ratio

        Parameters: 
            None
        
        Returns: 
            a string showing the team name and its win ratio
        """
        return f"{self._name}: {self.win_ratio()}"
    
class Conference:
    """
    This class represents a conference that has multiple teams.
    
    The class defines methods to add a team to the conference. Then calculate the average
    win ratio for all the teams in conference.
    """
    def __init__(self, conf):
        """
        Initilizes a Conference object with a name

        Parameters: 
            conf (str): The name of conference
        
        Returns: 
            None
        """
        # store the conf name and list of teams
        self._conf = conf
        self._teams = []

    def add(self, team):
        """
        Adds a team to conf

        Parameters: 
            team: the team to add to conference
        
        Returns: 
            None
        """
        # add the team to list of teams
        self._teams.append(team)

    def win_ratio_avg(self):
        """
        Calculates and returns the average win ratio
        for all the teams in conference

        Parameters: 
            None
        
        Returns: 
            the float of average win ratio for all teams in
            the conference
        """
        # calculate each team's win ratio
        total_win_rat = 0 
        # for each team add the win ratio
        for team in self._teams:
            total_win_rat += team.win_ratio()
        # restricts from dividing by 0
        if len(self._teams) > 0:
            return total_win_rat / len(self._teams)
        else:
            # return 0 if there are no teams
            return 0 
        
    def __contains__(self, team):
        """
        Checks if a team is in conference

        Parameters: 
           team: the team to be checked
        
        Returns: 
            returns True if the team is in conference
            returns False otherwise
        """
        # for each team check for teamname
        for t in self._teams:
            # return True of yes
            if t._name == team._name:
                return True
        # otherwise return False
        return False

class ConferenceSet:
    """
    This class represents multiple conferences and adding teams to their conferences
    
    The class defines methods that adds teams, finds the conferences with the highest win ratio, and 
    returns a string of all the conferences and their respective win ratios.
    """
    def __init__(self):
        """
        Initializes a ConeferenceSet object as an empty dict

        Parameters: 
            None
        
        Returns: 
            None
        """
        # Initilize a conference dict
        self._conferences = {}
    
    def add(self, team):
        """
        Adds a team to it's conference

        Parameters: 
            team: to add to its conference
        
        Returns: 
            None
        """
        # checks if the team's conference is not in dict
        if team._conf not in self._conferences:
            # add if it's not
            self._conferences[team._conf] = Conference(team._conf)
        # add team to conference
        self._conferences[team._conf].add(team)
    
    def best(self):
        """
        Returns the conferences with the highest average win
        ratio

        Parameters: 
            None
        
        Returns: 
            A list of conferences with the highest average win
            ratio
        """
        #list to store highest avg
        highest_avg = []
        maxC = 0
        # for each value of conference
        for conference in self._conferences.values():
            average = conference.win_ratio_avg()
            # add to list if its equal or higher than max average
            if average > maxC:
                maxC = average
                highest_avg = [conference]
            elif average == maxC:
                highest_avg.append(conference)
        return highest_avg

    def __str__(self):
        """
        A string representation of conferences and their average win ratio

        Parameters: 
            None
        
        Returns: 
            str: a string of each conference and average win ratio
        """
        # sort conferences and return string represenation
        final = []
        for n, conf in sorted(self._conferences.items()):
            final.append(f"{n} : {conf.win_ratio_avg()}")
        return "\n".join(final)
    
def main():
    """
    Reads an file and process the team and conference contents, then 
    prints the conferences with the highest average win ratios

        Parameters: 
            None
        
        Returns: 
            None
        """
    fname = input()
    # makes a object 
    conferences = ConferenceSet()
    # reads a file's contents
    f = open(fname, 'r')
    lines = f.readlines()
    f.close()
    # Adds each team to their conference
    for line in lines:
        line = line.strip()
        if line[0] != "#":
            team = Team(line)
            conferences.add(team)

    # stores conferences and win ratios in a dict 
    best = conferences.best()
    printout = {}
    for conf in best:
        printout[conf._conf] = conf.win_ratio_avg()
    # prints in alphabetical order
    for conf_n in sorted(printout.keys()):
        print(f"{conf_n} : {printout[conf_n]}")
main()