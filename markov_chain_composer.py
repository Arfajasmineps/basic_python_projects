from markov_chain_composer_graph import Graph
import random
import string



def get_words_from_text(file_path):

    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()


    text = text.lower()


    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )


    return text.split()




def make_graph(words):

    graph = Graph()

    previous_word = None


    for word in words:

        current_word = graph.add_vertex(word)


        if previous_word is not None:

            previous_word.increment_edge(current_word)


        previous_word = current_word



    graph.generate_probability_mapping()

    return graph




def compose(graph, words, length=50):

    result = []


    current = graph.get_vertex(
        random.choice(words)
    )


    for i in range(length):

        result.append(current.value)

        current = graph.get_next_word(current)



    return " ".join(result)




def start():

    # story.txt is in week3theory folder
    words = get_words_from_text(
        "story.txt"
    )


    graph = make_graph(words)


    print("\nGenerated Story:\n")

    print(
        compose(graph, words, 50)
    )




if __name__ == "__main__":

    print("Started")

    start()