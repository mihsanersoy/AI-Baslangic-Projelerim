from transformers import pipeline

Demo = pipeline(
    task="text2text-generation",
    model="google/flan-t5-base"
)
islem = input()

text="""The Eiffel Tower is a wrought-iron lattice tower on the Champ de Mars in Paris, France. 
It is named after the engineer Gustave Eiffel, whose company designed and built the tower. 
Locally nicknamed 'La dame de fer' (French for 'Iron Lady'), it was constructed from 1887 to 1889 as the centerpiece of the 1889 World's Fair."""

print(Demo(f"summarize:{text}", max_length = 50)[0]["generated_text"])

print(Demo(f"translate English to German: {text}")[0]["generated_text"])

print(Demo(f"question: Who designed the Eiffel Tower?")[0]["generated_text"])