Week 4 Notes – Lab 7: Prompting and Conversation Memory

1. Why do we send the whole messages list on every request, and where does the memory really live?

We send the whole messages list so the model can understand the previous conversation and respond with the correct context. The conversation memory lives in our Python program inside the "messages" list, not permanently inside the AI model.

2. Compare the zero-shot and few-shot replies from Step A4. How did they differ?

The zero-shot reply was more detailed and included four steps. The few-shot reply was shorter, more direct and followed the style of the examples. The zero-shot reply also included an invented support phone number, while the few-shot reply was more consistent with the examples.

3. What is one downside of adding examples to every request?

Adding examples increases the number of tokens sent to the model. This can increase API usage, cost and processing time.

4. In Step A5, did every message produce valid JSON? If not, what did the model reply instead?

Yes. All five customer messages produced valid JSON outputs with the required intent, urgency and summary fields.

5. Why is it risky to build a program that assumes the model's output is always valid JSON?

The model may sometimes return extra text, incorrect formatting or missing fields instead of valid JSON. This can cause errors in the program. Therefore, we use JSON parsing and error handling to check the output.

6. What pattern did the tokens sent columns show in Step A6, and why?

When keeping everything, token usage increased from 263 to 1,117 because the full conversation was sent every time. When keeping only the last four messages, token usage increased initially and then decreased from 708 to 680 because older messages were removed.

7. What did the trimmed conversation forget, and what is the trade-off?

The trimmed conversation forgot my first question, "What kinds of products does ShopSmart sell?" and incorrectly identified a later question as the first one. Trimming saves tokens and reduces cost, but the chatbot loses information from older conversations.

8. What temperature did you use for the chatbot and for the classifier, and why do they differ?

The chatbot used a temperature of 0.3 to produce natural and friendly responses. The classifier used a temperature of 0 to produce more consistent and predictable structured JSON outputs.

Part B

1. What is an embedding? Explain it as if to a friend who has never heard the word.

An embedding is a way of converting text into numbers so that a computer can understand and compare the meaning of sentences. Sentences with similar meanings usually have similar embeddings.

2. In Step B5, how did your predicted order of the six pairs compare with the real one? Which pair surprised you, and why?

I did not record my predicted order before running the experiment. The pair that surprised me most was "You can return opened shampoo" and "You cannot return opened shampoo". They received a very high similarity score of 0.94 even though they have opposite meanings.

3. What did the "can return" / "cannot return" pair show you about the limits of embeddings?

It showed that embeddings can identify similar topics but may not understand small differences such as the words "can" and "cannot". Therefore, the chatbot must carefully read the actual information before answering.

4. Look at your Step B6 results. Which questions did keyword search fail or get wrong, and what did meaning search do instead?

Keyword search failed to find the damaged parcel section because the question used different words. It also selected the wrong section for the payment question. Meaning search found the correct sections by understanding the meaning of the questions.

5. How did meaning search cope with your three questions (the paraphrase, the typing mistakes and the mixed-language question)?

Meaning search correctly found the returns and refunds section for the paraphrased question and the delivery section for the question with typing mistakes. However, it did not find the correct section for the mixed-language question "refund kab milega?". It ranked damaged or wrong items first instead.

6. What two sections did you add, and how did you make sure they were short, about one topic and consistent with the rest?

I added "Dish soap 500 ml" and "Privacy and your data". I used simple language, kept each section focused on one topic and made sure each section was around 40 to 60 words. I also tested both sections using questions in the similarity demo. Meaning search ranked the correct sections first.