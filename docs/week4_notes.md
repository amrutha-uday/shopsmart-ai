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