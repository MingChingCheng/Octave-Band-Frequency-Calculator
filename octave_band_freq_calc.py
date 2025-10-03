import numpy as np
import pandas as pd

"""According to Standard: ANSI S1.11-2004

    ref: https://law.resource.org/pub/us/cfr/ibr/002/ansi.s1.11.2004.pdf
    
"""
G_10 = 10 ** (3/10)     # octave ratio, base-10
G_2 = 2 ** (1)          # octave ratio, base-2
Fr = 1000               # Reference frequency 


def midband_frequency(G: float, b: int, x: int):
    """Calculate midband frequency

    Args:
        G (float): Octave ratio
        b (int): Octave designator
        x (int): Octave index
    
    
    """
    if b % 2 == 0:
        # b is even
        return G ** ((2*x-59)/(2*b)) * Fr
    else:
        # b is odd
        return G ** ((x-30)/b) * Fr
    



def nominal_frequency(f: float, accuracy: int = 1):
    """Calculate nominal frequency from midband frequency

    Args:
        f (float): Midband frequency
        accuracy (int, optional): Number of significant digits. Defaults to 1.
    """
    if left_digit(f) in [1, 2, 3, 4]:
        return round_significant_digits(f, accuracy+2)
    else:
        return round_significant_digits(f, accuracy+1)


def left_digit(f: float):
    f_str = str(f)
    return int(f_str[0])


def round_significant_digits(f: float, n: int):
    """round f to n significant digits

    examples
    --------
    - f = 41.567, n = 3 -> 45.6
    - f = 8785.2, n = 2 -> 8800

    """
    exponent = int(np.log10(f))
    coefficient = round( f / (10 ** exponent), n-1)

    return round( coefficient * (10 ** exponent), 1 )

def find_x(G: float, b: int, f: float):
    """Find proximate octave index, x from target frequency

    Arg:
        G (float): Octave ratio
        b (int): Octave designator
        f (float): Target frequency
    """
    
    if b % 2 == 0:
        x = (1/2) * ((np.log(f/Fr) / np.log(G) * 2*b) + 59)
    else:
        x = ((np.log(f/Fr) / np.log(G) * b) + 30)

    return round(x)



def octave_frequency(G: float, b: int, accuracy: int = 1) -> pd.DataFrame:
    octave_df = pd.DataFrame()

    low_x = find_x(G, b, 20) - 1
    high_x = find_x(G, b, 20000) + 1

    octave_df['x'] = range(low_x, high_x, 1)
    octave_df['Exact Midband'] = [midband_frequency(G_10, b, x) for x in octave_df['x']]
    octave_df['Nominal Frequency'] = [nominal_frequency(x, accuracy) for x in octave_df['Exact Midband']]

    return octave_df




if __name__ == "__main__":



    for b in [1, 3, 6, 9, 12, 24]:

        octave_df = octave_frequency(G_10, b, accuracy=1)
        octave_df.to_csv(f"octave_{b}.csv")

    for b in [48]:
        octave_df = octave_frequency(G_10, b, accuracy=2)
        octave_df.to_csv(f"octave_{b}.csv")


    