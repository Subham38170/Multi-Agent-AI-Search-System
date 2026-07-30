import streamlit as st
from sample_agent.agents import (
    build_reader_agent,
    build_search_agent,
    writer_chain,
    critic_chain
)
import time
from sample_agent.utils import save_pdf,save_word




st.set_page_config(
    page_title='Multi-Agent Research Assistant',
    page_icon="🤖",
    layout='wide'
)

st.title('AI Reasearch Assitant')
st.write('Enter a research topic and let the AI agents generate a report.')

topic = st.text_input('Research Topic')

if st.button('Start Research'):

    if not topic.strip():
        st.warning('Please eneter a research topic.')
        st.stop()
    
    pipeline_start = time.perf_counter()
    state = {
        'topic' : topic
    }

    progress = st.progress(0)

    with st.status('Running AI Agents...',expanded=True) as status:

        st.write('Search agent is searching...')
        
        #Searching Agent

        search_start = time.perf_counter()

        search_agent = build_search_agent()
        search_result = search_agent.invoke({
        "messages" : [("user", f"Find recent, reliable and detailed information about: {topic}")]
            })

        state['search_results'] = search_result['messages'][-1].content
        state["search_time"] = time.perf_counter() - search_start


        st.success(f"✅ Search Completed ({state['search_time']:.2f} sec)")
        progress.progress(25)

        with st.expander('Search Results'):
            st.write(state['search_results'])

        
        st.write('Reader Agent is reading the best source...')
        
        #Reader Agent
        reader_start = time.perf_counter()

        reader_agent = build_reader_agent()


        reader_result = reader_agent.invoke({
        "messages": [("user",
            f"Based on the following search results about '{topic}', "
            f"pick the most relevant URL and scrape it for deeper content.\n\n"
            f"Search Results:\n{state['search_results'][:800]}"
            )]
        })


        state['scraped_content'] = reader_result['messages'][-1].content

        reader_end = time.perf_counter()
        state["reader_time"] = reader_end - reader_start
        st.success(f"✅ Reader Completed ({state['reader_time']:.2f} sec)")
        
        progress.progress(50)

        with st.expander('Scraped Content'):
            st.write(state['scraped_content'])


        #Writer Agent
        st.write('Writer Agent is generating report ...')

        writer_start = time.perf_counter()

        research = (
            f"SEARCH RESULTS:\n\n{state['search_results']}\n\n"
            f"SCRAPED CONTENT:\n\n{state['scraped_content']}"
        )

        state["report"] = writer_chain.invoke({
            "topic": topic,
            "research": research
        })

        writer_end = time.perf_counter()
        state["writer_time"] = writer_end - writer_start

        st.success(f"✅ Report Generated ({state['writer_time']:.2f} sec)")

        progress.progress(75)

        st.subheader("📄 Research Report")
        st.markdown(state["report"])  


        #critic
        st.write("Critic Agent is reviewing...")
        critic_start = time.perf_counter()


        state["feedback"] = critic_chain.invoke({
            "report": state["report"]
        })

        critic_end = time.perf_counter()
        state["critic_time"] = critic_end - critic_start

        st.success(f"✅ Review Completed ({state['critic_time']:.2f} sec)")

        progress.progress(100)

        st.subheader("💡 Critic Feedback")
        st.write(state["feedback"])

        pipeline_end = time.perf_counter()
        state["total_time"] = pipeline_end - pipeline_start
        status.update(
            label="🎉 Research Pipeline Completed",
            state="complete"
        )

        st.divider()

        st.subheader("⏱️ Execution Time")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("🔍 Search", f"{state['search_time']:.2f} s")
        col2.metric("📖 Reader", f"{state['reader_time']:.2f} s")
        col3.metric("✍️ Writer", f"{state['writer_time']:.2f} s")
        col4.metric("🧐 Critic", f"{state['critic_time']:.2f} s")

        st.success(f"🚀 Total Pipeline Time: {state['total_time']:.2f} seconds")
        

        st.download_button(
            label="Download Report",
            data = state["report"],
            file_name="research_report.txt",
            mime="text/plain"
        )
        st.download_button(
            label="📄 Download Word Report",
            data=save_word(topic=state['topic'],report=state['report']),
            file_name=f"{state['topic']}.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )
        st.download_button(
            label="📕 Download PDF Report",
            data=save_pdf(topic=state['topic'],report=state['report']),
            file_name=f"{state['topic']}.pdf",
            mime="application/pdf"
        )
        



