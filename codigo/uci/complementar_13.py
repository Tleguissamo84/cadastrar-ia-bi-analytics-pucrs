"""Amplia o experimento original preservando alvo, 13 semanas e previsões pontuais."""
from pathlib import Path
import json,math
import numpy as np
import pandas as pd
HERE=Path(__file__).resolve().parents[2];ORIG=HERE
METHODS=['ultima_observada','media_4','ridge','sazonal_52']
def metrics(y,p):
 e=np.asarray(p)-np.asarray(y);den=float(np.abs(y).sum())
 return dict(n=len(y),MAE=float(np.abs(e).mean()),RMSE=float(np.sqrt((e*e).mean())),WAPE=100*float(np.abs(e).sum())/den if den else None,WAPE_numerador=float(np.abs(e).sum()),WAPE_denominador=den)
def ridge(X,y,point,alpha):
 mu=X.mean(0);sd=X.std(0);sd[sd==0]=1;z=(X-mu)/sd
 c=np.linalg.solve(z.T@z+alpha*np.eye(X.shape[1]),z.T@(y-y.mean()))
 return float(y.mean()+((point-mu)/sd)@c)
def predict(y,X,indices,alpha):
 predictions=[]
 for t in indices:
  mask=np.isfinite(y[:t])&np.isfinite(X[:t]).all(1)
  if not np.isfinite(y[t]) or not np.isfinite(X[t]).all() or mask.sum()<24:continue
  season=y[t-52] if t>=52 else np.nan
  if not np.isfinite(season):continue
  past=y[:t];last=past[np.isfinite(past)][-1]
  predictions.append(dict(t=int(t),observado=float(y[t]),ultima_observada=float(last),media_4=float(X[t,2]),ridge=ridge(X[:t][mask],y[:t][mask],X[t],alpha),sazonal_52=float(season),n_treino=int(mask.sum()),ultima_posicao_treino=int(np.flatnonzero(mask)[-1])))
 return predictions
def main():
 (HERE/'dados/refacao/experimento_unidades_13').mkdir(parents=True,exist_ok=True)
 f=pd.read_csv(ORIG/'dados/uci/serie_semanal.csv',sep=';',parse_dates=['semana']);dates=pd.DatetimeIndex(f.semana);s=f.set_index('semana').unidades;y=s.to_numpy(float)
 assert len(f)==104 and np.all(np.diff(dates.values)==np.timedelta64(7,'D'))
 X=np.column_stack([s.shift(1),s.shift(2),s.shift(1).rolling(4,min_periods=4).mean()])
 old=pd.read_csv(ORIG/'dados/uci/previsoes_teste.csv',sep=';',parse_dates=['semana'])
 original=json.loads((ORIG/'dados/uci/resumo.json').read_text(encoding='utf-8'))
 # Separação adicional para intervalos: primeiras 13 semanas do desenvolvimento tardio
 # selecionam alpha; as 26 seguintes só calibram. O teste original permanece intocado.
 grid=[]
 for alpha in [.01,.1,1.,10.,100.]:
  p=predict(y,X,range(52,65),alpha);grid.append(dict(alpha=alpha,**metrics(np.array([r['observado'] for r in p]),np.array([r['ridge'] for r in p]))))
 alpha=min(grid,key=lambda r:(r['MAE'],-r['alpha']))['alpha'];assert alpha==original['alpha']==1
 cal=predict(y,X,range(65,91),alpha);test=predict(y,X,range(91,104),alpha)
 assert len(cal)==26 and len(test)==13
 np.testing.assert_array_equal(dates[[r['t'] for r in test]],old.semana.to_numpy())
 differences={}
 for method in METHODS[:3]:
  differences[method]=float(np.max(np.abs(np.array([r[method] for r in test])-old[method].to_numpy())))
  assert differences[method]<1e-6
 rows=[];bands=[];forecasts=[];residuals=[]
 for method in METHODS:
  a=np.array([r['observado'] for r in test]);p=np.array([r[method] for r in test]);m=metrics(a,p)
  if method in original['metricas']:
   assert math.isclose(m['MAE'],original['metricas'][method]['mae'],abs_tol=1e-6)
   assert math.isclose(m['RMSE'],original['metricas'][method]['rmse'],abs_tol=1e-6)
  rows.append(dict(modelo=method,**m))
  res=np.sort(np.array([abs(r['observado']-r[method]) for r in cal]));radii={}
  for r in cal:residuals.append(dict(modelo=method,semana=str(dates[r['t']].date()),residuo_absoluto=abs(r['observado']-r[method]),alpha_escolhido_antes_calibracao=alpha))
  for level in [.8,.95]:
   k=math.ceil((len(res)+1)*level);assert k<=len(res);q=float(res[k-1]);radii[level]=q
   low=np.maximum(0,p-q);high=p+q;covered=(a>=low)&(a<=high)
   bands.append(dict(modelo=method,nivel=level,n_calibracao=len(res),ordem_quantile=k,raio=q,n_teste=len(test),cobertos=int(covered.sum()),cobertura_empirica=float(covered.mean()),largura_media=float(np.mean(high-low))))
  for r in test:
   t=r['t'];assert dates[t]-dates[t-52]==pd.Timedelta(days=364)
   forecasts.append(dict(modelo=method,semana=str(dates[t].date()),origem=str((dates[t]-pd.Timedelta(days=1)).date()),observado=r['observado'],previsao=r[method],inferior_80=max(0,r[method]-radii[.8]),superior_80=r[method]+radii[.8],inferior_95=max(0,r[method]-radii[.95]),superior_95=r[method]+radii[.95],n_treino_ridge=r['n_treino'],ultima_semana_treino=str(dates[r['ultima_posicao_treino']].date()),calibracao_fim=str(dates[90].date()),validacao_fim=str(dates[64].date()),alpha=alpha))
 for name,data in [('unidades_13_metricas.csv',rows),('unidades_13_intervalos.csv',bands),('unidades_13_previsoes.csv',forecasts),('unidades_13_residuos_calibracao.csv',residuals),('unidades_13_selecao_alpha.csv',grid)]:
  pd.DataFrame(data).to_csv(HERE/'dados/refacao/experimento_unidades_13'/name,index=False,sep=';',encoding='utf-8-sig')
 summary=dict(alvo='unidades_semanais_registradas_no_recorte_original',teste_inicio=str(dates[91].date()),teste_fim=str(dates[103].date()),teste_n=13,calibracao_inicio=str(dates[65].date()),calibracao_fim=str(dates[90].date()),calibracao_n=26,validacao_adicional_inicio=str(dates[52].date()),validacao_adicional_fim=str(dates[64].date()),validacao_adicional_n=8,alpha=alpha,metodo='Ridge expansivo com lags 1/2 e média 4; padronização só no passado; solução NumPy equivalente às previsões scikit-learn originais',diferenca_maxima_predicoes_publicadas=differences,metricas=rows,intervalos=bands,protocolo_adicional='Original: 39 semanas de validação, 34 avaliáveis. Intervalos: divisão retrospectiva adicional dessas 39 em 13 de seleção e 26 de calibração. O alpha reobtido é o mesmo 1.0 e as 13 previsões originais não mudam. Quantis congelados antes do teste; ajuste expansivo em cada origem somente com semanas anteriores.',limites='A divisão é uma decisão adicional retrospectiva, não um protocolo predefinido em 26/11. Oito origens de seleção e 26 resíduos são poucos. Dependência e sazonalidade não permitem garantia nominal; cobertura empírica é informada mesmo quando baixa. Alvo externo não mede demanda real do Cadastrar.IA.')
 (HERE/'dados/refacao/experimento_unidades_13/unidades_13_resumo.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
 print(json.dumps(summary,ensure_ascii=True))
if __name__=='__main__':main()
