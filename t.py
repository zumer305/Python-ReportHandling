import csv
import os
import argparse
import math
from collections import defaultdict
#set MOVIES_CSV_PATH=C:\Users\Hp\Desktop\task\movies.csv


# -------------------------------
# 1. Movie Data Structure
# -------------------------------
class Movie:
    def __init__(self, title, original_title, year, genre,
                 rating, votes, runtime):
        self.title = title
        self.original_title = original_title
        self.year = int(year)
        self.genre = genre
        self.rating = float(rating)
        self.votes = int(votes)
        self.runtime = float(runtime)


# -------------------------------
# 2. Parser Class
# -------------------------------
class MovieParser:
    def __init__(self, file_path):
        self.file_path = file_path
        self.movies = []

    def parse(self):
        if not os.path.exists(self.file_path):
            raise FileNotFoundError("CSV file not found!")

        with open(self.file_path, newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)

            for row in reader:
                try:
                   
                    movie = Movie(
                        title=row['originalTitle'],      # Using originalTitle
                        original_title=row['originalTitle'],
                        year=row['startYear'],           # startYear
                        genre=row['genres'],             # genres
                        rating=row['rating'],            # rating
                        votes=row['numVotes'],           # numVotes
                        runtime=row['runtimeMinutes']    # runtimeMinutes
                    )
                    self.movies.append(movie)
                except Exception:
                    # Skip bad rows
                    continue

        return self.movies


# -------------------------------
# 3. Results Data Structure
# -------------------------------
class ReportResults:
    def __init__(self):
        self.data = {}


# -------------------------------
# 4. Report Generator Class
# -------------------------------
class ReportGenerator:
    def __init__(self, movies):
        self.movies = movies

    # -------- Report 1 --------
    def report_by_year(self, year):
        filtered = [m for m in self.movies if m.year == year]

        if not filtered:
            print("No movies found for this year.")
            return

        highest = max(filtered, key=lambda x: x.rating)
        lowest = min(filtered, key=lambda x: x.rating)
        avg_runtime = sum(m.runtime for m in filtered) / len(filtered)

        print(f"Highest rating: {highest.rating} - {highest.title}")
        print(f"Lowest rating: {lowest.rating} - {lowest.title}")
        print(f"Average mean minutes: {round(avg_runtime, 1)}")

    # -------- Report 2 -------- ratings sum/total
    def report_by_genre(self, genre):
        filtered = [m for m in self.movies if genre.lower() in m.genre.lower()]

        if not filtered:
            print("No movies found for this genre.")
            return

        avg_rating = sum(m.rating for m in filtered) / len(filtered)

        print(f"Movies found: {len(filtered)}")
        print(f"Average mean rating: {round(avg_rating, 1)}")

    # -------- Report 3 --------
    def report_top_votes(self, year):
        filtered = [m for m in self.movies if m.year == year]

        if not filtered:
            print("No movies found for this year.")
            return

        # Sort by votes
        filtered.sort(key=lambda x: x.votes, reverse=True)

        top_movies = filtered[:10]

        max_votes = top_movies[0].votes
        x = math.ceil(max_votes / 80)

        for movie in top_movies:
            likes = math.ceil(movie.votes / x)
            emoji_line = "😀" * likes

            print(f"{movie.title}")
            print(f"{emoji_line} {movie.votes}")


# -------------------------------
# 5. Argument Validation
# -------------------------------
def validate_args(args):
    if not (args.r or args.g or args.v):
        raise ValueError("At least one report flag must be provided.")


# -------------------------------
# 6. Main Function
# -------------------------------
def main():
    parser = argparse.ArgumentParser(description="Movie Reports Generator")

    parser.add_argument('-r', type=int, help="Report by year")
    parser.add_argument('-g', type=str, help="Report by genre")
    parser.add_argument('-v', type=int, help="Top voted movies by year")

    args = parser.parse_args()

    try:
        validate_args(args)
    except ValueError as e:
        print(e)
        return

    # Get file path from environment
    file_path = os.getenv("MOVIES_CSV_PATH")

    if not file_path:
        print("Environment variable MOVIES_CSV_PATH not set.")
        return

    # Parse data
    parser = MovieParser(file_path)
    movies = parser.parse()

    # Generate reports
    generator = ReportGenerator(movies)

    if args.r:
        print("\n--- Report by Year ---")
        generator.report_by_year(args.r)

    if args.g:
        print("\n--- Report by Genre ---")
        generator.report_by_genre(args.g)

    if args.v:
        print("\n--- Top Voted Movies ---")
        generator.report_top_votes(args.v)


# -------------------------------
# Entry Point
# -------------------------------
if __name__ == "__main__":
    main()





























