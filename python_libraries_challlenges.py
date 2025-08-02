import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import requests

def numpy_operations():
    """Demonstrate NumPy numerical operations"""
    print("\n=== NumPy Operations ===")
    arr = np.arange(1, 11)  # Create array 1-10
    print(f"Array: {arr}")
    print(f"Mean: {np.mean(arr):.2f}")

def pandas_operations():
    """Demonstrate pandas data manipulation"""
    print("\n=== Pandas Operations ===")
    data = {
        'Name': ['Alice', 'Bob', 'Charlie', 'David'],
        'Age': [25, 30, 35, 40],
        'Salary': [50000, 60000, 70000, 80000]
    }
    df = pd.DataFrame(data)
    print("DataFrame:")
    print(df)
    print("\nSummary Statistics:")
    print(df.describe())

def requests_operations():
    """Demonstrate web requests with the requests library"""
    print("\n=== Requests API Call ===")
    try:
        response = requests.get('https://api.github.com/repos/python/cpython')
        if response.status_code == 200:
            repo_data = response.json()
            print(f"Python CPython repository info:")
            print(f"Stars: {repo_data['stargazers_count']:,}")
            print(f"Forks: {repo_data['forks_count']:,}")
            print(f"Open Issues: {repo_data['open_issues_count']:,}")
        else:
            print(f"API request failed with status code: {response.status_code}")
    except Exception as e:
        print(f"Error making API request: {e}")

def matplotlib_operations():
    """Demonstrate data visualization with matplotlib"""
    print("\n=== Matplotlib Visualization ===")
    x = np.linspace(0, 10, 100)
    y = np.sin(x)
    
    plt.figure(figsize=(8, 4))
    plt.plot(x, y, label='sin(x)', color='blue')
    plt.title('Sine Wave Visualization')
    plt.xlabel('X-axis')
    plt.ylabel('Y-axis')
    plt.legend()
    plt.grid(True)
    plt.show()

def main():
    numpy_operations()
    pandas_operations()
    requests_operations()
    matplotlib_operations()

if __name__ == "__main__":
    main()
