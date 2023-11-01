from primer_class import Primer

class Overhang(Primer):

    def __init__(self, sequence):#, orientation="forward"):
        
        super().__init__(sequence)

    def base_complement(self, nucleotide):
        return super().base_complement(nucleotide)

    @property
    def is_dna_palindrome(self):
        """This property checks if the given overhang sequence can self-hybridise in an annealing reaction. This is bad for biological applications, like DNA assembly."""
        sense = self._primer_sequence
        if len(sense) % 2 == 0:
            antisense = sense[::-1]
            for base1, base2 in list(zip(sense, antisense)):
                if base1 != self.base_complement(base2):
                    return False
                
            return True
        return False
    
    @property
    def homopolymer_percent(self):
        homopolymer_length = super().homopolymer_check()
        homopolymer_ratio = homopolymer_length / self.length
        return round(homopolymer_ratio*100, 2)
    
    
def main():
    test = Overhang("tggga")
    print(test)
    # print(test.name)
    print(f"length: {test.length}")
    print(f"sequence: {test.sequence}")
    print(f"Is palindrome? {test.is_dna_palindrome}")
    print(f"The GC% is {test.gc_percentage}")
    print(f"The homopolymer % is: {test.homopolymer_percent}")
    return

if __name__ =="__main__":
    main()