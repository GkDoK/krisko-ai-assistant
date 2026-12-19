import { useState, type FormEvent } from "react";
import { createRoot } from "react-dom/client";
import "./style.css";

type Source = {document_id:string;title:string;position:number;content:string;score:number};
type Answer = {answer:string;sources:Source[]};
type Exchange = {question:string;result:Answer};
async function post<T>(path:string,body?:unknown):Promise<T>{
  const response=await fetch("/api"+path,{method:"POST",headers:{"Content-Type":"application/json"},body:body===undefined?undefined:JSON.stringify(body)});
  if(!response.ok){const data=await response.json().catch(()=>null);throw new Error(typeof data?.detail==="string"?data.detail:"Falha na requisição ("+response.status+")");}
  return response.json() as Promise<T>;
}
function App(){
  const [title,setTitle]=useState("");const [content,setContent]=useState("");
  const [question,setQuestion]=useState("");const [history,setHistory]=useState<Exchange[]>([]);
  const [busy,setBusy]=useState(false);const [indexing,setIndexing]=useState(false);
  const [pendingId,setPendingId]=useState("");const [notice,setNotice]=useState("");const [error,setError]=useState("");
  const [chatError,setChatError]=useState("");
  async function ingest(e:FormEvent){e.preventDefault();setIndexing(true);setError("");setNotice("");
    try{let id=pendingId;if(!id){const doc=await post<{id:string;chunks:number}>("/documents",{title,text:content});id=doc.id;setPendingId(id);}
      const result=await post<{indexed_chunks:number}>("/documents/"+id+"/index");
      setNotice(result.indexed_chunks+" fragmentos indexados.");setPendingId("");setTitle("");setContent("");
    }catch(e){setError(e instanceof Error?e.message:"Erro inesperado");}finally{setIndexing(false);}
  }
  async function ask(e:FormEvent){e.preventDefault();const q=question.trim();if(!q||busy)return;setBusy(true);setChatError("");
    try{const result=await post<Answer>("/ask",{question:q});setHistory(h=>[...h,{question:q,result}]);setQuestion("");}
    catch(e){setChatError(e instanceof Error?e.message:"Erro inesperado");}finally{setBusy(false);}
  }
  return <div className="shell"><aside><div className="brand"><span>K</span> KRISKO <small>AI ASSISTANT</small></div><h2>Base de conhecimento</h2><p>Adicione textos para consultar com IA.</p><form onSubmit={ingest}><button type="button" disabled={indexing||!!pendingId} onClick={()=>{setTitle("Política de entrega — demonstração");setContent("As entregas padrão levam de 3 a 5 dias úteis após a confirmação do pagamento. O suporte ao cliente funciona de segunda a sexta, das 9h às 18h.");setQuestion("Qual é o prazo de entrega padrão?");setNotice("");setError("");}}>Carregar exemplo</button><label>Título<input required maxLength={200} value={title} disabled={indexing||!!pendingId} onChange={e=>setTitle(e.target.value)}/></label><label>Documento<textarea required maxLength={100000} rows={9} value={content} disabled={indexing||!!pendingId} onChange={e=>setContent(e.target.value)}/></label><button disabled={indexing}>{indexing?"Indexando…":pendingId?"Tentar indexar novamente":"Adicionar e indexar"}</button></form>{notice&&<p role="status">{notice}</p>}{error&&<p role="alert" className="error">{error}</p>}<footer>Ambiente local • Use documentos de demonstração</footer></aside><main><header><h1>Assistente de conhecimento</h1><p>Respostas com fontes da sua base documental.</p></header><section className="conversation" aria-live="polite">{history.length===0&&<div className="empty"><div className="orb">K</div><h2>O que você quer descobrir?</h2><p>Adicione um documento e faça uma pergunta sobre ele.</p></div>}{history.map((item,i)=><article key={i}><div className="question">{item.question}</div><div className="answer"><strong>KRISKO AI</strong><p>{item.result.answer}</p>{item.result.sources.length===0&&<small>Sem fontes citadas. Não utilize esta resposta como informação confirmada.</small>}{item.result.sources.map((s,j)=><details key={j}><summary>{s.title} · Fragmento {s.position+1}</summary><p>{s.content}</p><small>Similaridade: {s.score.toFixed(2)}</small></details>)}</div></article>)}{busy&&<p role="status">Consultando documentos…</p>}</section>{chatError&&<p role="alert" className="error">{chatError}</p>}<form className="composer" onSubmit={ask}><input aria-label="Sua pergunta" placeholder="Pergunte sobre seus documentos…" maxLength={2000} value={question} disabled={busy} onChange={e=>setQuestion(e.target.value)}/><button disabled={busy||!question.trim()}>Enviar</button></form><small className="disclaimer">A IA pode cometer erros. Confira as fontes.</small></main></div>;
}
createRoot(document.getElementById("root")!).render(<App/>);
