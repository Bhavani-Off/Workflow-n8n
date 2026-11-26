
from agents.query_analyzer import query_analyzer
from agents.response_generator import response_generator
from agents.quality_reviewer import quality_reviewer
from agents.decision_maker import decision_maker

MAX_RETRIES = 2


class SupportWorkflow:

    def process_ticket(self, issue: str):

        # Step 1: Analyze customer issue
        analysis = query_analyzer.analyze(issue)

        print("Query Analysis:", analysis)

        response = None
        review = None

        # Step 2: Generate and review response
        for attempt in range(MAX_RETRIES + 1):

            response = response_generator.generate(
                issue,
                analysis
            )

            review = quality_reviewer.review(
                issue,
                analysis,
                response
            )

            print("Quality Review:", review)

            # Step 3: Make final decision
            decision = decision_maker.decide(
                issue,
                analysis,
                review
            )

            print("Workflow Decision:", decision)

            if decision == "AUTO_REPLY":
                return {
                    "analysis": analysis,
                    "response": response,
                    "review": review,
                    "decision": "AUTO_REPLY",
                    "status": "Automatically processed",
                    "retry_count": attempt
                }

            if decision == "HUMAN_REVIEW":
                return {
                    "analysis": analysis,
                    "response": response,
                    "review": review,
                    "decision": "HUMAN_REVIEW",
                    "status": "Waiting for human support",
                    "retry_count": attempt
                }

            if decision == "REGENERATE":
                print(
                    f"Regenerating response: Attempt {attempt + 1}"
                )
                continue

        # Step 4: Retry limit reached
        return {
            "analysis": analysis,
            "response": response or (
                "Thank you for contacting OkDollar Support. "
                "Our support team will review your request."
            ),
            "review": review,
            "decision": "HUMAN_REVIEW",
            "status": "Maximum retry limit reached",
            "retry_count": MAX_RETRIES
        }


support_workflow = SupportWorkflow()
