import axios from "axios"
import { Util } from "./Util"

export class ClientController{
    private routerApiFrefix = "api/analyze-cv"
    public getListJD(start:number = 0, limit:number = 0){
        return axios.get(`${Util.API_URL}/${this.routerApiFrefix}/list-jd`, {
            params:{
                start: start,
                limit: limit
            }
        })
    }
    public getJDById(id:any){
        return axios.get(`${Util.API_URL}/${this.routerApiFrefix}/jd-by-id`,{
            params:{
                id: id
            }
        })
    }
    public sendCV(postData:any){
        let formData = new FormData(); 
        formData.append("id_jd", postData.idJd);
        formData.append("file", postData.file);
        return axios.post(`${Util.API_URL}/${this.routerApiFrefix}/create-cv`, formData, {
            headers: {
                "Content-Type": "multipart/form-data",
            },
        })
    }
    public createNewJD(postData:any){
        let formData = new FormData(); 
        formData.append("title", postData.title);
        formData.append("salary", postData.salary);
        formData.append("file", postData.file);
        return axios.post(`${Util.API_URL}/${this.routerApiFrefix}/create-jd`, formData, {
            headers: {
                "Content-Type": "multipart/form-data",
            },
        })
    }
    public getListCV(){
        return axios.get(`${Util.API_URL}/${this.routerApiFrefix}/list-cv`)
    }
    public getCVById(id:any){
        return axios.get(`${Util.API_URL}/${this.routerApiFrefix}/cv-by-id`,{
            params:{
                id: id
            }
        })
    }
}