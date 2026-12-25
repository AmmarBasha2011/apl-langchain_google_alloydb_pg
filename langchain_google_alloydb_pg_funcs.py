"""مولّد تلقائياً — مكتبة langchain_google_alloydb_pg لـ APL.

مكتبة langchain_google_alloydb_pg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langchain_google_alloydb_pg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCHAIN_GOOGLE_ALLOYDB_PG_FUNCS = {
    "مكتبة_اسينك_تشات_ميساج_هيستوري_اسينك_الوي_DB_تشات_ميساج_هيستوري": "langchain_google_alloydb_pg.async_chat_message_history.AsyncAlloyDBChatMessageHistory",
    "مكتبة_اسينك_تشات_ميساج_هيستوري_اسينك_الوي_DB_تشات_ميساج_هيستوري_إنشاء": "langchain_google_alloydb_pg.async_chat_message_history.AsyncAlloyDBChatMessageHistory.create",
    "مكتبة_اسينك_تشات_ميساج_هيستوري_اسينك_الوي_DB_تشات_ميساج_هيستوري_اد_ميساج": "langchain_google_alloydb_pg.async_chat_message_history.AsyncAlloyDBChatMessageHistory.aadd_message",
    "مكتبة_اسينك_تشات_ميساج_هيستوري_اسينك_الوي_DB_تشات_ميساج_هيستوري_اد_ميساجيس": "langchain_google_alloydb_pg.async_chat_message_history.AsyncAlloyDBChatMessageHistory.aadd_messages",
    "مكتبة_اسينك_تشات_ميساج_هيستوري_اسينك_الوي_DB_تشات_ميساج_هيستوري_اكلير": "langchain_google_alloydb_pg.async_chat_message_history.AsyncAlloyDBChatMessageHistory.aclear",
    "مكتبة_اسينك_تشات_ميساج_هيستوري_اسينك_الوي_DB_تشات_ميساج_هيستوري_امسح": "langchain_google_alloydb_pg.async_chat_message_history.AsyncAlloyDBChatMessageHistory.clear",
    "مكتبة_اسينك_تشيكبوينت_اسينك_الوي_DB_سافير": "langchain_google_alloydb_pg.async_checkpoint.AsyncAlloyDBSaver",
    "مكتبة_اسينك_تشيكبوينت_اسينك_الوي_DB_سافير_إنشاء": "langchain_google_alloydb_pg.async_checkpoint.AsyncAlloyDBSaver.create",
    "مكتبة_اسينك_تشيكبوينت_اسينك_الوي_DB_سافير_ابوت": "langchain_google_alloydb_pg.async_checkpoint.AsyncAlloyDBSaver.aput",
    "مكتبة_اسينك_تشيكبوينت_اسينك_الوي_DB_سافير_ابوت_وريتيس": "langchain_google_alloydb_pg.async_checkpoint.AsyncAlloyDBSaver.aput_writes",
    "مكتبة_اسينك_تشيكبوينت_اسينك_الوي_DB_سافير_اجيت_صف": "langchain_google_alloydb_pg.async_checkpoint.AsyncAlloyDBSaver.aget_tuple",
    "مكتبة_اسينك_تشيكبوينت_اسينك_الوي_DB_سافير_اليست": "langchain_google_alloydb_pg.async_checkpoint.AsyncAlloyDBSaver.alist",
    "مكتبة_اسينك_تشيكبوينت_اسينك_الوي_DB_سافير_بوت": "langchain_google_alloydb_pg.async_checkpoint.AsyncAlloyDBSaver.put",
    "مكتبة_اسينك_تشيكبوينت_اسينك_الوي_DB_سافير_بوت_وريتيس": "langchain_google_alloydb_pg.async_checkpoint.AsyncAlloyDBSaver.put_writes",
    "مكتبة_اسينك_تشيكبوينت_اسينك_الوي_DB_سافير_جلب_صف": "langchain_google_alloydb_pg.async_checkpoint.AsyncAlloyDBSaver.get_tuple",
    "مكتبة_اسينك_تشيكبوينت_اسينك_الوي_DB_سافير_قائمة": "langchain_google_alloydb_pg.async_checkpoint.AsyncAlloyDBSaver.list",
    "مكتبة_اسينك_فيكتورستور_اسينك_الوي_DB_فيكتور_ستور": "langchain_google_alloydb_pg.async_vectorstore.AsyncAlloyDBVectorStore",
    "مكتبة_اسينك_فيكتورستور_اسينك_الوي_DB_فيكتور_ستور_أضف_يماجيس": "langchain_google_alloydb_pg.async_vectorstore.AsyncAlloyDBVectorStore.add_images",
    "مكتبة_اسينك_فيكتورستور_اسينك_الوي_DB_فيكتور_ستور_اد_يماجيس": "langchain_google_alloydb_pg.async_vectorstore.AsyncAlloyDBVectorStore.aadd_images",
    "مكتبة_اسينك_فيكتورستور_اسينك_الوي_DB_فيكتور_ستور_اسيميلاريتي_سيرتش_يماج": "langchain_google_alloydb_pg.async_vectorstore.AsyncAlloyDBVectorStore.asimilarity_search_image",
    "مكتبة_اسينك_فيكتورستور_اسينك_الوي_DB_فيكتور_ستور_سيميلاريتي_سيرتش_يماج": "langchain_google_alloydb_pg.async_vectorstore.AsyncAlloyDBVectorStore.similarity_search_image",
    "مكتبة_اسينك_فيكتورستور_اسينك_الوي_DB_فيكتور_ستور_ضبط_مينتينانك_ورك_ميم": "langchain_google_alloydb_pg.async_vectorstore.AsyncAlloyDBVectorStore.set_maintenance_work_mem",
    "مكتبة_اسينك_لودير_اسينك_الوي_DB_دوكومينت_سافير": "langchain_google_alloydb_pg.async_loader.AsyncAlloyDBDocumentSaver",
    "مكتبة_اسينك_لودير_اسينك_الوي_DB_دوكومينت_سافير_إنشاء": "langchain_google_alloydb_pg.async_loader.AsyncAlloyDBDocumentSaver.create",
    "مكتبة_اسينك_لودير_اسينك_الوي_DB_دوكومينت_سافير_اد_دوكومينتس": "langchain_google_alloydb_pg.async_loader.AsyncAlloyDBDocumentSaver.aadd_documents",
    "مكتبة_اسينك_لودير_اسينك_الوي_DB_دوكومينت_سافير_اديليت": "langchain_google_alloydb_pg.async_loader.AsyncAlloyDBDocumentSaver.adelete",
    "مكتبة_اسينك_لودير_اسينك_الوي_DB_لودير": "langchain_google_alloydb_pg.async_loader.AsyncAlloyDBLoader",
    "مكتبة_اسينك_لودير_اسينك_الوي_DB_لودير_إنشاء": "langchain_google_alloydb_pg.async_loader.AsyncAlloyDBLoader.create",
    "مكتبة_اسينك_لودير_اسينك_الوي_DB_لودير_الازي_حمّل": "langchain_google_alloydb_pg.async_loader.AsyncAlloyDBLoader.alazy_load",
    "مكتبة_اسينك_لودير_اسينك_الوي_DB_لودير_الود": "langchain_google_alloydb_pg.async_loader.AsyncAlloyDBLoader.aload",
    "مكتبة_اسينك_لودير_جسون_فورماتير": "langchain_google_alloydb_pg.async_loader.json_formatter",
    "مكتبة_اسينك_لودير_كسف_فورماتير": "langchain_google_alloydb_pg.async_loader.csv_formatter",
    "مكتبة_اسينك_لودير_نص_فورماتير": "langchain_google_alloydb_pg.async_loader.text_formatter",
    "مكتبة_اسينك_لودير_يامل_فورماتير": "langchain_google_alloydb_pg.async_loader.yaml_formatter",
    "مكتبة_تشات_ميساج_هيستوري_الوي_DB_تشات_ميساج_هيستوري": "langchain_google_alloydb_pg.chat_message_history.AlloyDBChatMessageHistory",
    "مكتبة_تشات_ميساج_هيستوري_الوي_DB_تشات_ميساج_هيستوري_أضف_ميساج": "langchain_google_alloydb_pg.chat_message_history.AlloyDBChatMessageHistory.add_message",
    "مكتبة_تشات_ميساج_هيستوري_الوي_DB_تشات_ميساج_هيستوري_أضف_ميساجيس": "langchain_google_alloydb_pg.chat_message_history.AlloyDBChatMessageHistory.add_messages",
    "مكتبة_تشات_ميساج_هيستوري_الوي_DB_تشات_ميساج_هيستوري_إنشاء": "langchain_google_alloydb_pg.chat_message_history.AlloyDBChatMessageHistory.create",
    "مكتبة_تشات_ميساج_هيستوري_الوي_DB_تشات_ميساج_هيستوري_إنشاء_تزامن": "langchain_google_alloydb_pg.chat_message_history.AlloyDBChatMessageHistory.create_sync",
    "مكتبة_تشات_ميساج_هيستوري_الوي_DB_تشات_ميساج_هيستوري_اد_ميساج": "langchain_google_alloydb_pg.chat_message_history.AlloyDBChatMessageHistory.aadd_message",
    "مكتبة_تشات_ميساج_هيستوري_الوي_DB_تشات_ميساج_هيستوري_اد_ميساجيس": "langchain_google_alloydb_pg.chat_message_history.AlloyDBChatMessageHistory.aadd_messages",
    "مكتبة_تشات_ميساج_هيستوري_الوي_DB_تشات_ميساج_هيستوري_اكلير": "langchain_google_alloydb_pg.chat_message_history.AlloyDBChatMessageHistory.aclear",
    "مكتبة_تشات_ميساج_هيستوري_الوي_DB_تشات_ميساج_هيستوري_امسح": "langchain_google_alloydb_pg.chat_message_history.AlloyDBChatMessageHistory.clear",
    "مكتبة_تشيكبوينت_الوي_DB_سافير": "langchain_google_alloydb_pg.checkpoint.AlloyDBSaver",
    "مكتبة_تشيكبوينت_الوي_DB_سافير_إنشاء": "langchain_google_alloydb_pg.checkpoint.AlloyDBSaver.create",
    "مكتبة_تشيكبوينت_الوي_DB_سافير_إنشاء_تزامن": "langchain_google_alloydb_pg.checkpoint.AlloyDBSaver.create_sync",
    "مكتبة_تشيكبوينت_الوي_DB_سافير_ابوت": "langchain_google_alloydb_pg.checkpoint.AlloyDBSaver.aput",
    "مكتبة_تشيكبوينت_الوي_DB_سافير_ابوت_وريتيس": "langchain_google_alloydb_pg.checkpoint.AlloyDBSaver.aput_writes",
    "مكتبة_تشيكبوينت_الوي_DB_سافير_اجيت_صف": "langchain_google_alloydb_pg.checkpoint.AlloyDBSaver.aget_tuple",
    "مكتبة_تشيكبوينت_الوي_DB_سافير_اليست": "langchain_google_alloydb_pg.checkpoint.AlloyDBSaver.alist",
    "مكتبة_تشيكبوينت_الوي_DB_سافير_بوت": "langchain_google_alloydb_pg.checkpoint.AlloyDBSaver.put",
    "مكتبة_تشيكبوينت_الوي_DB_سافير_بوت_وريتيس": "langchain_google_alloydb_pg.checkpoint.AlloyDBSaver.put_writes",
    "مكتبة_تشيكبوينت_الوي_DB_سافير_جلب_صف": "langchain_google_alloydb_pg.checkpoint.AlloyDBSaver.get_tuple",
    "مكتبة_تشيكبوينت_الوي_DB_سافير_قائمة": "langchain_google_alloydb_pg.checkpoint.AlloyDBSaver.list",
    "مكتبة_تولس_الوي_DB_تول_خطأ": "langchain_google_alloydb_pg.tools.AlloyDBToolError",
    "مكتبة_تولس_الوي_DB_سوماري_تول": "langchain_google_alloydb_pg.tools.AlloyDBSummaryTool",
    "مكتبة_تولس_الوي_DB_سوماري_تول_تشيك_اديتيونال_ينستروكتيونس": "langchain_google_alloydb_pg.tools.AlloyDBSummaryTool.check_additional_instructions",
    "مكتبة_تولس_الوي_DB_سوماري_تول_تشيك_موديل_يد": "langchain_google_alloydb_pg.tools.AlloyDBSummaryTool.check_model_id",
    "مكتبة_تولس_الوي_DB_سوماري_تول_موديل_بوست_ينيت": "langchain_google_alloydb_pg.tools.AlloyDBSummaryTool.model_post_init",
    "مكتبة_تولس_الوي_DB_سينتيمينت_تول": "langchain_google_alloydb_pg.tools.AlloyDBSentimentTool",
    "مكتبة_تولس_الوي_DB_سينتيمينت_تول_تشيك_موديل_يد": "langchain_google_alloydb_pg.tools.AlloyDBSentimentTool.check_model_id",
    "مكتبة_تولس_الوي_DB_سينتيمينت_تول_موديل_بوست_ينيت": "langchain_google_alloydb_pg.tools.AlloyDBSentimentTool.model_post_init",
    "مكتبة_تولس_الوي_DB_يف_تول": "langchain_google_alloydb_pg.tools.AlloyDBIfTool",
    "مكتبة_تولس_الوي_DB_يف_تول_تشيك_موديل_يد": "langchain_google_alloydb_pg.tools.AlloyDBIfTool.check_model_id",
    "مكتبة_تولس_الوي_DB_يف_تول_موديل_بوست_ينيت": "langchain_google_alloydb_pg.tools.AlloyDBIfTool.model_post_init",
    "مكتبة_تولس_الوي_DB_يف_ينبوت": "langchain_google_alloydb_pg.tools.AlloyDBIfInput",
    "مكتبة_تولس_الوي_DB_يف_ينبوت_تشيك_شرط": "langchain_google_alloydb_pg.tools.AlloyDBIfInput.check_condition",
    "مكتبة_تولس_سوماري_ينبوت": "langchain_google_alloydb_pg.tools.SummaryInput",
    "مكتبة_تولس_سوماري_ينبوت_تشيك_اديتيونال_ينستروكتيونس": "langchain_google_alloydb_pg.tools.SummaryInput.check_additional_instructions",
    "مكتبة_تولس_سوماري_ينبوت_تشيك_كونتينت": "langchain_google_alloydb_pg.tools.SummaryInput.check_content",
    "مكتبة_تولس_سينتيمينت_ينبوت": "langchain_google_alloydb_pg.tools.SentimentInput",
    "مكتبة_تولس_سينتيمينت_ينبوت_تشيك_كونتينت": "langchain_google_alloydb_pg.tools.SentimentInput.check_content",
    "مكتبة_دوكومينت_كومبريسور_الوي_DB_دوكومينت_كومبريسور": "langchain_google_alloydb_pg.document_compressor.AlloyDBDocumentCompressor",
    "مكتبة_دوكومينت_كومبريسور_الوي_DB_دوكومينت_كومبريسور_اكومبريس_دوكومينتس": "langchain_google_alloydb_pg.document_compressor.AlloyDBDocumentCompressor.acompress_documents",
    "مكتبة_دوكومينت_كومبريسور_الوي_DB_دوكومينت_كومبريسور_تشيك_موديل_يد": "langchain_google_alloydb_pg.document_compressor.AlloyDBDocumentCompressor.check_model_id",
    "مكتبة_دوكومينت_كومبريسور_الوي_DB_دوكومينت_كومبريسور_كومبريس_دوكومينتس": "langchain_google_alloydb_pg.document_compressor.AlloyDBDocumentCompressor.compress_documents",
    "مكتبة_فيكتورستور_الوي_DB_فيكتور_ستور": "langchain_google_alloydb_pg.vectorstore.AlloyDBVectorStore",
    "مكتبة_فيكتورستور_الوي_DB_فيكتور_ستور_أضف_يماجيس": "langchain_google_alloydb_pg.vectorstore.AlloyDBVectorStore.add_images",
    "مكتبة_فيكتورستور_الوي_DB_فيكتور_ستور_إنشاء": "langchain_google_alloydb_pg.vectorstore.AlloyDBVectorStore.create",
    "مكتبة_فيكتورستور_الوي_DB_فيكتور_ستور_إنشاء_تزامن": "langchain_google_alloydb_pg.vectorstore.AlloyDBVectorStore.create_sync",
    "مكتبة_فيكتورستور_الوي_DB_فيكتور_ستور_اد_يماجيس": "langchain_google_alloydb_pg.vectorstore.AlloyDBVectorStore.aadd_images",
    "مكتبة_فيكتورستور_الوي_DB_فيكتور_ستور_اسيت_مينتينانك_ورك_ميم": "langchain_google_alloydb_pg.vectorstore.AlloyDBVectorStore.aset_maintenance_work_mem",
    "مكتبة_فيكتورستور_الوي_DB_فيكتور_ستور_اسيميلاريتي_سيرتش_يماج": "langchain_google_alloydb_pg.vectorstore.AlloyDBVectorStore.asimilarity_search_image",
    "مكتبة_فيكتورستور_الوي_DB_فيكتور_ستور_سيميلاريتي_سيرتش_يماج": "langchain_google_alloydb_pg.vectorstore.AlloyDBVectorStore.similarity_search_image",
    "مكتبة_فيكتورستور_الوي_DB_فيكتور_ستور_ضبط_مينتينانك_ورك_ميم": "langchain_google_alloydb_pg.vectorstore.AlloyDBVectorStore.set_maintenance_work_mem",
    "مكتبة_لودير_الوي_DB_دوكومينت_سافير": "langchain_google_alloydb_pg.loader.AlloyDBDocumentSaver",
    "مكتبة_لودير_الوي_DB_دوكومينت_سافير_أضف_دوكومينتس": "langchain_google_alloydb_pg.loader.AlloyDBDocumentSaver.add_documents",
    "مكتبة_لودير_الوي_DB_دوكومينت_سافير_إنشاء": "langchain_google_alloydb_pg.loader.AlloyDBDocumentSaver.create",
    "مكتبة_لودير_الوي_DB_دوكومينت_سافير_إنشاء_تزامن": "langchain_google_alloydb_pg.loader.AlloyDBDocumentSaver.create_sync",
    "مكتبة_لودير_الوي_DB_دوكومينت_سافير_احذف": "langchain_google_alloydb_pg.loader.AlloyDBDocumentSaver.delete",
    "مكتبة_لودير_الوي_DB_دوكومينت_سافير_اد_دوكومينتس": "langchain_google_alloydb_pg.loader.AlloyDBDocumentSaver.aadd_documents",
    "مكتبة_لودير_الوي_DB_دوكومينت_سافير_اديليت": "langchain_google_alloydb_pg.loader.AlloyDBDocumentSaver.adelete",
    "مكتبة_لودير_الوي_DB_لودير": "langchain_google_alloydb_pg.loader.AlloyDBLoader",
    "مكتبة_لودير_الوي_DB_لودير_إنشاء": "langchain_google_alloydb_pg.loader.AlloyDBLoader.create",
    "مكتبة_لودير_الوي_DB_لودير_إنشاء_تزامن": "langchain_google_alloydb_pg.loader.AlloyDBLoader.create_sync",
    "مكتبة_لودير_الوي_DB_لودير_الازي_حمّل": "langchain_google_alloydb_pg.loader.AlloyDBLoader.alazy_load",
    "مكتبة_لودير_الوي_DB_لودير_الود": "langchain_google_alloydb_pg.loader.AlloyDBLoader.aload",
    "مكتبة_لودير_الوي_DB_لودير_حمّل": "langchain_google_alloydb_pg.loader.AlloyDBLoader.load",
    "مكتبة_لودير_الوي_DB_لودير_كسول_حمّل": "langchain_google_alloydb_pg.loader.AlloyDBLoader.lazy_load",
    "مكتبة_موديل_ماناجير_الوي_DB_موديل": "langchain_google_alloydb_pg.model_manager.AlloyDBModel",
    "مكتبة_موديل_ماناجير_الوي_DB_موديل_ماناجير": "langchain_google_alloydb_pg.model_manager.AlloyDBModelManager",
    "مكتبة_موديل_ماناجير_الوي_DB_موديل_ماناجير_إنشاء": "langchain_google_alloydb_pg.model_manager.AlloyDBModelManager.create",
    "مكتبة_موديل_ماناجير_الوي_DB_موديل_ماناجير_إنشاء_تزامن": "langchain_google_alloydb_pg.model_manager.AlloyDBModelManager.create_sync",
    "مكتبة_موديل_ماناجير_الوي_DB_موديل_ماناجير_اجيت_موديل": "langchain_google_alloydb_pg.model_manager.AlloyDBModelManager.aget_model",
    "مكتبة_موديل_ماناجير_الوي_DB_موديل_ماناجير_ادروب_موديل": "langchain_google_alloydb_pg.model_manager.AlloyDBModelManager.adrop_model",
    "مكتبة_موديل_ماناجير_الوي_DB_موديل_ماناجير_اكريت_موديل": "langchain_google_alloydb_pg.model_manager.AlloyDBModelManager.acreate_model",
    "مكتبة_موديل_ماناجير_الوي_DB_موديل_ماناجير_اليست_موديلس": "langchain_google_alloydb_pg.model_manager.AlloyDBModelManager.alist_models",
    "مكتبة_يمبيدينجس_الوي_DB_يمبيدينجس": "langchain_google_alloydb_pg.embeddings.AlloyDBEmbeddings",
    "مكتبة_يمبيدينجس_الوي_DB_يمبيدينجس_إنشاء": "langchain_google_alloydb_pg.embeddings.AlloyDBEmbeddings.create",
    "مكتبة_يمبيدينجس_الوي_DB_يمبيدينجس_إنشاء_تزامن": "langchain_google_alloydb_pg.embeddings.AlloyDBEmbeddings.create_sync",
    "مكتبة_يمبيدينجس_الوي_DB_يمبيدينجس_اموديل_يكسيستس": "langchain_google_alloydb_pg.embeddings.AlloyDBEmbeddings.amodel_exists",
    "مكتبة_يمبيدينجس_الوي_DB_يمبيدينجس_ايمبيد_دوكومينتس": "langchain_google_alloydb_pg.embeddings.AlloyDBEmbeddings.aembed_documents",
    "مكتبة_يمبيدينجس_الوي_DB_يمبيدينجس_ايمبيد_كويري": "langchain_google_alloydb_pg.embeddings.AlloyDBEmbeddings.aembed_query",
    "مكتبة_يمبيدينجس_الوي_DB_يمبيدينجس_ايمبيد_يماج": "langchain_google_alloydb_pg.embeddings.AlloyDBEmbeddings.aembed_image",
    "مكتبة_يمبيدينجس_الوي_DB_يمبيدينجس_موديل_يكسيستس": "langchain_google_alloydb_pg.embeddings.AlloyDBEmbeddings.model_exists",
    "مكتبة_يمبيدينجس_الوي_DB_يمبيدينجس_يمبيد_دوكومينتس": "langchain_google_alloydb_pg.embeddings.AlloyDBEmbeddings.embed_documents",
    "مكتبة_يمبيدينجس_الوي_DB_يمبيدينجس_يمبيد_كويري": "langchain_google_alloydb_pg.embeddings.AlloyDBEmbeddings.embed_query",
    "مكتبة_يمبيدينجس_الوي_DB_يمبيدينجس_يمبيد_كويري_ينلين": "langchain_google_alloydb_pg.embeddings.AlloyDBEmbeddings.embed_query_inline",
    "مكتبة_يمبيدينجس_الوي_DB_يمبيدينجس_يمبيد_كويري_ينلين_تيمبلات": "langchain_google_alloydb_pg.embeddings.AlloyDBEmbeddings.embed_query_inline_template",
    "مكتبة_يمبيدينجس_الوي_DB_يمبيدينجس_يمبيد_يماج": "langchain_google_alloydb_pg.embeddings.AlloyDBEmbeddings.embed_image",
    "مكتبة_ينجين_الوي_DB_ينجين": "langchain_google_alloydb_pg.engine.AlloyDBEngine",
    "مكتبة_ينجين_الوي_DB_ينجين_ابلي_فيكتور_اسيست_سبيك": "langchain_google_alloydb_pg.engine.AlloyDBEngine.aapply_vector_assist_spec",
    "مكتبة_ينجين_الوي_DB_ينجين_ابلي_فيكتور_اسيست_سبيك_2": "langchain_google_alloydb_pg.engine.AlloyDBEngine.apply_vector_assist_spec",
    "مكتبة_ينجين_الوي_DB_ينجين_اجيت_فيكتور_اسيست_ريكومينداتيونس": "langchain_google_alloydb_pg.engine.AlloyDBEngine.aget_vector_assist_recommendations",
    "مكتبة_ينجين_الوي_DB_ينجين_اديفين_فيكتور_اسيست_سبيك": "langchain_google_alloydb_pg.engine.AlloyDBEngine.adefine_vector_assist_spec",
    "مكتبة_ينجين_الوي_DB_ينجين_ارون_اوتو_كولومناريزاتيون": "langchain_google_alloydb_pg.engine.AlloyDBEngine.arun_auto_columnarization",
    "مكتبة_ينجين_الوي_DB_ينجين_افروم_ينستانك": "langchain_google_alloydb_pg.engine.AlloyDBEngine.afrom_instance",
    "مكتبة_ينجين_الوي_DB_ينجين_افوريكاست": "langchain_google_alloydb_pg.engine.AlloyDBEngine.aforecast",
    "مكتبة_ينجين_الوي_DB_ينجين_اينابل_كولومنار_ينجين": "langchain_google_alloydb_pg.engine.AlloyDBEngine.aenable_columnar_engine",
    "مكتبة_ينجين_الوي_DB_ينجين_جلب_فيكتور_اسيست_ريكومينداتيونس": "langchain_google_alloydb_pg.engine.AlloyDBEngine.get_vector_assist_recommendations",
    "مكتبة_ينجين_الوي_DB_ينجين_ديفين_فيكتور_اسيست_سبيك": "langchain_google_alloydb_pg.engine.AlloyDBEngine.define_vector_assist_spec",
    "مكتبة_ينجين_الوي_DB_ينجين_شغّل_اوتو_كولومناريزاتيون": "langchain_google_alloydb_pg.engine.AlloyDBEngine.run_auto_columnarization",
    "مكتبة_ينجين_الوي_DB_ينجين_فروم_كونيكتيون_نص": "langchain_google_alloydb_pg.engine.AlloyDBEngine.from_connection_string",
    "مكتبة_ينجين_الوي_DB_ينجين_فروم_ينجين_ارجس": "langchain_google_alloydb_pg.engine.AlloyDBEngine.from_engine_args",
    "مكتبة_ينجين_الوي_DB_ينجين_فروم_ينستانك": "langchain_google_alloydb_pg.engine.AlloyDBEngine.from_instance",
    "مكتبة_ينجين_الوي_DB_ينجين_فوريكاست": "langchain_google_alloydb_pg.engine.AlloyDBEngine.forecast",
    "مكتبة_ينجين_الوي_DB_ينجين_ينابل_كولومنار_ينجين": "langchain_google_alloydb_pg.engine.AlloyDBEngine.enable_columnar_engine",
    "مكتبة_ينجين_الوي_DB_ينجين_ينيت_تشات_هيستوري_تابل": "langchain_google_alloydb_pg.engine.AlloyDBEngine.ainit_chat_history_table",
    "مكتبة_ينجين_الوي_DB_ينجين_ينيت_تشات_هيستوري_تابل_2": "langchain_google_alloydb_pg.engine.AlloyDBEngine.init_chat_history_table",
    "مكتبة_ينجين_الوي_DB_ينجين_ينيت_تشيكبوينت_تابل": "langchain_google_alloydb_pg.engine.AlloyDBEngine.ainit_checkpoint_table",
    "مكتبة_ينجين_الوي_DB_ينجين_ينيت_تشيكبوينت_تابل_2": "langchain_google_alloydb_pg.engine.AlloyDBEngine.init_checkpoint_table",
    "مكتبة_ينجين_الوي_DB_ينجين_ينيت_دوكومينت_تابل": "langchain_google_alloydb_pg.engine.AlloyDBEngine.ainit_document_table",
    "مكتبة_ينجين_الوي_DB_ينجين_ينيت_دوكومينت_تابل_2": "langchain_google_alloydb_pg.engine.AlloyDBEngine.init_document_table",
    "مكتبة_ينجين_الوي_DB_ينجين_ينيتياليز_يمبيدينجس": "langchain_google_alloydb_pg.engine.AlloyDBEngine.ainitialize_embeddings",
    "مكتبة_ينجين_الوي_DB_ينجين_ينيتياليز_يمبيدينجس_2": "langchain_google_alloydb_pg.engine.AlloyDBEngine.initialize_embeddings",
    "مكتبة_ينديكسيس_IVF_فهرس": "langchain_google_alloydb_pg.indexes.IVFIndex",
    "مكتبة_ينديكسيس_IVF_فهرس_فهرس_خيارات": "langchain_google_alloydb_pg.indexes.IVFIndex.index_options",
    "مكتبة_ينديكسيس_IVF_كويري_خيارات": "langchain_google_alloydb_pg.indexes.IVFQueryOptions",
    "مكتبة_ينديكسيس_IVF_كويري_خيارات_إلى_باراميتير": "langchain_google_alloydb_pg.indexes.IVFQueryOptions.to_parameter",
    "مكتبة_ينديكسيس_IVF_كويري_خيارات_إلى_نص": "langchain_google_alloydb_pg.indexes.IVFQueryOptions.to_string",
    "مكتبة_ينديكسيس_سكا_NN_فهرس": "langchain_google_alloydb_pg.indexes.ScaNNIndex",
    "مكتبة_ينديكسيس_سكا_NN_فهرس_جلب_فهرس_فونكتيون": "langchain_google_alloydb_pg.indexes.ScaNNIndex.get_index_function",
    "مكتبة_ينديكسيس_سكا_NN_فهرس_فهرس_خيارات": "langchain_google_alloydb_pg.indexes.ScaNNIndex.index_options",
    "مكتبة_ينديكسيس_سكا_NN_كويري_خيارات": "langchain_google_alloydb_pg.indexes.ScaNNQueryOptions",
    "مكتبة_ينديكسيس_سكا_NN_كويري_خيارات_إلى_باراميتير": "langchain_google_alloydb_pg.indexes.ScaNNQueryOptions.to_parameter",
    "مكتبة_ينديكسيس_سكا_NN_كويري_خيارات_إلى_نص": "langchain_google_alloydb_pg.indexes.ScaNNQueryOptions.to_string",
}

LANGCHAIN_GOOGLE_ALLOYDB_PG_CONSTS = {
    "مكتبة_اسينك_تشيكبوينت_TASKS": "langchain_google_alloydb_pg.async_checkpoint.TASKS",
    "مكتبة_اسينك_تشيكبوينت_تشيكبوينتس_TABLE": "langchain_google_alloydb_pg.async_checkpoint.CHECKPOINTS_TABLE",
    "مكتبة_اسينك_لودير_افتراضي_كونتينت_COL": "langchain_google_alloydb_pg.async_loader.DEFAULT_CONTENT_COL",
    "مكتبة_اسينك_لودير_افتراضي_ميتاداتا_COL": "langchain_google_alloydb_pg.async_loader.DEFAULT_METADATA_COL",
    "مكتبة_تشيكبوينت_تشيكبوينتس_TABLE": "langchain_google_alloydb_pg.checkpoint.CHECKPOINTS_TABLE",
    "مكتبة_دوكومينت_كومبريسور_RANK_QUERY": "langchain_google_alloydb_pg.document_compressor.RANK_QUERY",
    "مكتبة_لودير_افتراضي_كونتينت_COL": "langchain_google_alloydb_pg.loader.DEFAULT_CONTENT_COL",
    "مكتبة_لودير_افتراضي_ميتاداتا_COL": "langchain_google_alloydb_pg.loader.DEFAULT_METADATA_COL",
    "مكتبة_ينجين_TYPE_تشيكينج": "langchain_google_alloydb_pg.engine.TYPE_CHECKING",
    "مكتبة_ينجين_USER_AGENT": "langchain_google_alloydb_pg.engine.USER_AGENT",
    "مكتبة_ينجين_تشيكبوينتس_TABLE": "langchain_google_alloydb_pg.engine.CHECKPOINTS_TABLE",
    "مكتبة_ينديكسيس_افتراضي_INDEX_NAME_سوفيكس": "langchain_google_alloydb_pg.indexes.DEFAULT_INDEX_NAME_SUFFIX",
}

IMPORT_MODULES = ['langchain_google_alloydb_pg', 'langchain_google_alloydb_pg.async_chat_message_history', 'langchain_google_alloydb_pg.async_checkpoint', 'langchain_google_alloydb_pg.async_loader', 'langchain_google_alloydb_pg.async_vectorstore', 'langchain_google_alloydb_pg.chat_message_history', 'langchain_google_alloydb_pg.checkpoint', 'langchain_google_alloydb_pg.document_compressor', 'langchain_google_alloydb_pg.embeddings', 'langchain_google_alloydb_pg.engine', 'langchain_google_alloydb_pg.indexes', 'langchain_google_alloydb_pg.loader', 'langchain_google_alloydb_pg.model_manager', 'langchain_google_alloydb_pg.tools', 'langchain_google_alloydb_pg.vectorstore']
IMPORT_CHECK = r"(?<![\w.])(?:langchain_google_alloydb_pg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCHAIN_GOOGLE_ALLOYDB_PG_HELP = [
    "# langchain_google_alloydb_pg - مكتبة langchain_google_alloydb_pg للغة APL",
]

_LANGCHAIN_GOOGLE_ALLOYDB_PG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langchain_google_alloydb_pg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCHAIN_GOOGLE_ALLOYDB_PG_CONSTS:
        return LANGCHAIN_GOOGLE_ALLOYDB_PG_CONSTS[word]
    if word in LANGCHAIN_GOOGLE_ALLOYDB_PG_FUNCS:
        return LANGCHAIN_GOOGLE_ALLOYDB_PG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCHAIN_GOOGLE_ALLOYDB_PG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCHAIN_GOOGLE_ALLOYDB_PG_TOKEN.sub(_langchain_google_alloydb_pg_replace, text)
