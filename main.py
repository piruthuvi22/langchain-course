from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq

load_dotenv()


def main():
    print("Hello from langchain-course!")
    information = """
    Piruthuviraj Ravichandran, known across developer communities by his online handle piruthuvi22, is a Sri Lankan software engineer specializing in full-stack web development and backend engineering. He holds a Bachelor of Science (Honours) in Information Technology from the University of Moratuwa, where he built a foundation in software architecture, database management, and modern application engineering. Throughout his academic and professional journey, he has focused on developing scalable, production-ready systems, RESTful APIs, microservices, and enterprise-grade applications. His technical repertoire spans front-end, back-end, mobile, and cloud technologies, including React.js, React Native, Node.js, Express.js, TypeScript, Java, GoLang, Spring Boot, MongoDB, and Amazon Web Services. [1] (https://github.com/piruthuvi22), [2] (https://lk.linkedin.com/in/piruthuviraj), [3] (https://medium.com/@piruthuviraj22)
    His digital presence reflects an active commitment to continuous learning, open-source development, and sharing technical knowledge. On GitHub, under the username piruthuvi22, he curates repositories that demonstrate end-to-end engineering capabilities, ranging from cross-platform mobile applications like stayU built with React Native to full-stack MERN CRUD architectures and backend services. On LinkedIn, he highlights his progression as a software engineer, sharing milestones such as earning front-end development library certifications from freeCodeCamp alongside updates on his work in backend infrastructure and cloud integration. [1] (https://lk.linkedin.com/posts/piruthuviraj_frontend-freecodecamp-development-activity-6834344264680525824-htBw), [2] (https://github.com/piruthuvi22), [3] (https://lk.linkedin.com/in/piruthuviraj), [4] (https://medium.com/@piruthuviraj22)
    Beyond writing code, Piruthuviraj contributes to the developer community through technical writing on Medium under the handle piruthuviraj22. His published articles serve as practical, step-by-step guides for fellow developers, covering topics such as building custom hooks in React, understanding synchronous and asynchronous execution in JavaScript, creating full-stack CRUD applications with MongoDB, Express, and React, and deploying full-stack projects using platforms like Heroku and Netlify. In addition to his software engineering and writing pursuits, he has demonstrated problem-solving and product ideation skills in competitive arenas, earning recognition as a semifinalist in the AIESEC IDEALIZE all-island ideathon. [1] (https://github.com/piruthuvi22), [2] (https://medium.com/@piruthuviraj22)
    """

    summary_template = """
    Given information {information} about a person I want you to create:
    1. A short summary
    2. Two interesting facts about them
    """

    summary_prompt_template = PromptTemplate(
        input_variables=["information"], template=summary_template
    )

    llm = ChatGroq(temperature=0, model="qwen/qwen3.8-27b")
    chain = summary_prompt_template | llm
    response = chain.invoke(input={"information": information})
    print(response.content)

if __name__ == "__main__":
    main()
