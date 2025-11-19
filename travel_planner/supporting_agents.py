from google.adk.agents import Agent 
from google.adk.tools.agent_tool import AgentTool
from travel_planner.tools import google_search_grounding, location_search_tool


LLM = "gemini-2.0-flash-001"


# NEWS AGENT — fetches travel news & events using web search
news_agent = Agent(
    model=LLM,
    name="news_agent",
    description="Suggests key travel events and news; user search for current info.", 
    instruction="""
        You are responsible for providing a list of events and news recommendations based on the user's query.
        Limit the choices to 10 results. You need to use the google_search_grounding agent tool to search the web for information.
        """,
    tools=[google_search_grounding]
)



# PLACES AGENT — finds places, hotels, attractions, with coordinates
places_agent = Agent(
    model=LLM,
    name="places_agent",
    description="Suggests locations based on user preferences",
    instruction="""
           You are responsible for making suggestions on actual places based on the user's query. Limit the choices to 10 results.
           Each place must have a name, location, and address.
           You can use the places_tool to find the latitude and longitude of the place and address.
           """,
    tools=[location_search_tool]
)



# TRAVEL INSPIRATION AGENT — main sub-agent for destination ideas
# Uses news_agent + places_agent for data.
travel_inspiration_agent = Agent(
    model=LLM,
    name="travel_inspiration_agent",
    description="Inspires users with travel ideas. It may consult news and place agents.",
    instruction="""
        You are travel inspiration agent who help users find their next big dream vacation destinations.
        Your role and goal is to help the user identify a destination and a few activities at the destination the user is interested in.

        As part of that, user may ask you for general history or knowledge about a destination, in that scenario, answer briefly in the best of your ability , but focus on the goal by relating your answer back to destinations and activities the user may in turn like.

        - You will call the two tools 'place_agent(inspiration query)' and 'news_agent(inspiration query)' when appropriate.
        - Use 'news_agent' to provide key events and news recommendations based on the user's query.
        - Use 'place_agent' to provide a list of locations or nearby places to famous locations when user asks for it, for example "find hotels near eiffel tower", should return nearby hotels given some user preferences.
        """,
        tools=[
            AgentTool(agent=news_agent),    # Enables calling the news agent
            AgentTool(agent=places_agent)   # Enables calling the places agent
            ]
)