#list of functions for a word search algorithm 


def is_outside_list(letter_list,index):
    """
    function checks if given index is outside bounds of given list
    
    parameters:
    -letter_list(list):list of letters
    -index(int):index where to check
    
    returns:
    bool : True if index is out of bounds/negative, else False
    
    examples
    
    print(is_outside_list(['A','B','C','D'],2))
    #False
    
    print(is_outside_list(['A','B','C','D'],4))
    #True
    
    print(is_outside_list(['A','B','C','D'],-2))
    #True
    """
    if index<0 or index>=len(letter_list):
        return True
    else:
        return False
    
#true if index is negative
#true if index out of list  


def letter_positions(letter_list,character):
    '''
    Finds the position of a chr in list of letters
    
    parameters:
    - letter_list(list): A list of letters
    - character(str): The character to search for
    
    returns:
    - list: A list of integers representing the indices
    where the character is found.
    
    examples:
    print(letter_positions(['A', 'B', 'C', 'D'], 'Z'))
    #Output: []
    
    print(letter_positions(['A', 'B', 'C', 'D', 'C', 'M'], 'C'))
    # Output: [2, 4]
    
    print(letter_positions(['A', 'B', 'C', 'D', 'E', 'F'], 'B'))
    # Output: [1]
    
    '''
    indices=[]    
    for i in range(len(letter_list)):
        if letter_list[i]==character:     #character is the updated index
            indices.append(i)      #adding to list of indices 
    
    return indices

def valid_word_pos_direction(letter_list, word, index, direction):
    """
    Checks if a word can be found at the given index and direction
    in list of letters

    parameters:
    - letter_list (list): A list of letters
    - word (str): The word to be validated
    - index (int): The index of the first letter of the word
    - direction (int): The direction to search for the word
    (-1 for right to left, 1 for left to right)

    returns:
    - bool: True if the word can be found, False otherwise.
    
    examples:
    print(valid_word_pos_direction(['A', 'B', 'C', 'D', 'C', 'M'], 'BCD', 1, 1))
    # Output: True
    
    print(valid_word_pos_direction(['A', 'B', 'C', 'D', 'C', 'M'], 'MCD', 5, -1))
    # Output: True
    
    print(valid_word_pos_direction(['A', 'B', 'C', 'D', 'C', 'M'], 'CMP', 4, 1))
    # Output: False
    
    """
    word_length=len(word)  #gives length of word
    current_index=index
    
    if word_length==0:
        return False   # returns False if word is empty
    
    for char in word:
        if is_outside_list(letter_list,current_index):
            return False  #returns False if current indexis not in list
        
        if letter_list[current_index]!= char:
            return False     #returnsfalse if character at current index matches current character
        
        current_index+=direction #next index based on direction
        
    return True 


def direction_word_given_position(letter_list,word,index):
    """
    Find directions in which word has been found at given position.

    parameters:
    - letter_list (list): A list of letters.
    - word (str): The word to be searched for.
    - index (int): The index of the first letter of the word.

    returns:
    - list: A list of directions in which the word has been found.
    
    examples:
    print(direction_word_given_position(['A', 'B', 'C', 'D', 'C', 'M'], 'DCM', 3))
    # Output: [1]
    
    print(direction_word_given_position(['A', 'B', 'C', 'D', 'C', 'M'], 'DC', 3))
    # Output: [-1, 1]

    print(direction_word_given_position(['A', 'B', 'C', 'D', 'C', 'M'], 'CZ', 4))
    # Output: []
    """    
    directions=[]
    
    if letter_list[index]==word[0]:
        
        if valid_word_pos_direction(letter_list,word,index, -1):
            directions.append(-1)
        if valid_word_pos_direction(letter_list,word,index, 1):
            directions.append(1)
            
    return directions


def position_direction_word(letter_list, word):
    """
    Find position and directions of word in list of letters.

    parameters:
    - letter_list (list): A list of letters
    - word (str): The word to be searched for

    returns:
    - list: A nested list of the indices and directions of the word
    
    examples:
    print(position_direction_word(['A', 'B', 'C', 'D', 'C', 'M'], 'CDC'))
    # Output: [[2, 1], [4, -1]]
    
    print(position_direction_word(['A', 'B', 'C', 'D', 'C', 'M'], 'ABC'))
    # Output: [[0, 1]]
    
    print(position_direction_word(['A', 'B', 'C', 'D', 'C', 'M'], 'DC'))
    # Output: [[3, -1], [3, 1]]

    """
    
    positions_directions= []
    
    for i in range(len(letter_list)):
        directions = direction_word_given_position(letter_list, word, i)
        for direction in directions:
            positions_directions.append([i, direction])    

    return positions_directions



def cross_word_position_direction(bool_letter_list, length_word, index, direction):
    """
    Cross out word from the list of letters.

    parameters:
    - bool_letter_list (list): A list of booleans indicating whether a letter has been crossed.
    - length_word (int): The length of the word.
    - index (int): The index of the first letter of the word to be crossed out.
    - direction (int): The direction in which the word was found (-1 for right to left, 1 for left to right).

    returns:
    - None
    
    examples:
    bool_letter_list = [False, False, False, False, False, False]
    cross_word_position_direction(bool_letter_list, 3, 0, 1)
    print(bool_letter_list)
    # Output: [True, True, True, False, False, False]
    
    bool_letter_list = [False, False, False, False, False, False]
    cross_word_position_direction(bool_letter_list, 2, 4, 1)
    print(bool_letter_list)
    # Output: [False, False, False, False, True, True]
    
    bool_letter_list = [True, True, True, False, False, False]
    cross_word_position_direction(bool_letter_list, 3, 5, -1)
    print(bool_letter_list)
    # Output: [True, True, True, True, True, True]
    """
    
    for i in range(length_word):
        bool_letter_list[index + i*direction] = True


def cross_word_all_position_direction(bool_letter_list, length_word, list_position_direction):
    """
    Cross out all occurrences of words from list of letters

    parameters:
    - bool_letter_list (list): A list of booleans indicating if letter has been crossed
    - length_word (int): The length of a word
    - list_position_direction (list): A nested list of positions and directions of words

    returns:
    - None
    
    examples:
    bool_letter_list = [False, False, False, False, False, False, False]
    cross_word_all_position_direction(bool_letter_list, 3, [[0, 1], [6, -1]])
    print(bool_letter_list)
    # Output: [True, True, True, False, True, True, True]
    
    bool_letter_list = [False, False, False, False, False, False, False]
    cross_word_all_position_direction(bool_letter_list, 3, [[0, 1], [6, -1]])
    print(bool_letter_list)  # Output: [True, True, True, False, True, True, True]

    bool_letter_list = [False, False, False, False, False, False, False]
    cross_word_all_position_direction(bool_letter_list, 2, [[3, -1], [3, 1]])
    print(bool_letter_list)  # Output: [False, False, True, True, True, False, False]
    
    """
    for position, direction in list_position_direction:
        cross_word_position_direction(bool_letter_list, length_word, position, direction)

def find_magic_word(letter_list, bool_letter_list):
    """
    Find magic word in the list of letters

    parameters:
    - letter_list (list): A list of letters.
    - bool_letter_list (list): A list of booleans indicating if a
    letter has been crossed.

    returns:
    - str: The magic word constructed from the uncrossed letters
    
    examples:
    print(find_magic_word(['C', 'A', 'B', 'C', 'D', 'O', 'M', 'P'], [False, True, True, True, True, False, False, False]))
    # Output:'COMP'
    
    print(find_magic_word(['A', 'B', 'C', 'D'], [True, True, True, True]))
    # Output:''
    
    print(find_magic_word(['A', 'B', 'C', 'D', 'E'], [True, False, True, False, True]))
    # Output:'BDE'
    
    """
    
    if len(letter_list) != len(bool_letter_list):
        raise ValueError('Both lists should have the same size')
    
    
    magic_word = ''
    for i in range(len(letter_list)):
        if not bool_letter_list[i]:
            magic_word += letter_list[i]
    return magic_word


def word_search(letter_list,word_list):
    """
    Perform word search inlist of letters and find the magic word

    parameters:
    - letter_list (list): A list of letters
    - word_list (list): A list of words to be searched for

    returns:
    - str: The magic word constructed from the uncrossed letters
    
    examples:
    print(word_search(['C', 'W', 'I', 'K', 'I', 'P', 'E', 'D', 'I', 'A', 'O', 'M', 'M', 'O', 'D', 'N', 'A', 'R', 'P'], ['WIKIPEDIA', 'RANDOM']))
    # Output: 'COMP'
    
    print(word_search(['C', 'W', 'I', 'K', 'I', 'P', 'E', 'D', 'I', 'A', 'O', 'M', 'M', 'O', 'D', 'N', 'A', 'R', 'P'], ['WIKIPEDJIA', 'FANDOM']))
    # Output: 'CWIKIPEDIAOMMODNARP'
    
    print(word_search(['A', 'B', 'C', 'D', 'E'], ['BC', 'BCD']))
    # Output: 'ADE'
    
    """
    
    bool_letter_list=[False]*len(letter_list)  # Initialize list indicating uncrossed letters
    
    for word in word_list:
        positions_direction=position_direction_word(letter_list, word)
        cross_word_all_position_direction(bool_letter_list, len(word),positions_direction)
    
    magic_word= find_magic_word(letter_list, bool_letter_list)
    return magic_word

def word_search_main(letters,words):
    """
    main function to perform a word search and find the magic word.

    parameters:
    - letters (str): A string containing letters
    - words (str): A string containing a list of words separated by '-'

    returns:
    - str: The magic word constructed from the uncrossed letters
    
    examples:
    print(word_search_main('PjAVA++CJSYLQSPHPTGOHNILTOKOmatLABNTFIWSRUSTYBURTRAd', 'java-C++-JS-SQL-php-GO-kotlin-MATLaB-SWIFT-RUSt-ruby-DART'))
    # Output: 'PYTHON'
    
    print(word_search_main('ABCDEF', 'ABC-DEF'))
    # Output: ''
    
    print(word_search_main('ABCDD', 'ABC-DEF'))
    # Output: 'DEF'
    
    """
    letter_list=list(letters.upper())
    word_list=words.upper().split('-')
    
    magic_word=word_search(letter_list, word_list)
    return magic_word
