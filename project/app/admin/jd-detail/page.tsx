// @ts-nocheck
"use client";
import { ClientController } from "@/app/controller/ClientController";
import NavAdmin from "@/app/layout/NavAdmin";
import { Button, Card, Input, Upload,Col, Row, message } from "antd";
import { useEffect, useState } from "react";

export default function DetailJDPage(prop:any){

    const [jd, setJd] = useState<any>(null)
    const [postData, setPostData] = useState<any>({
        title:null,
        file: null,
        salary:0
    })
    const props = {
        beforeUpload: async (file:any) => {
            setPostData({...postData, file: file})
            return false;
        }
    }
    function onChangeInput(e:any, field:string){
        setPostData({...postData, [field]: e.target.value})
    }
    function createNewJD(){
        new ClientController().createNewJD(postData)
        .then(res=>{
            message.success("Create JD successfully")
        })
        .catch(err=>{
            console.log(err)
        })
    }
    useEffect(()=>{
        const params = new URLSearchParams(window.location.search);
        const id = params.get("id");
        new ClientController().getJDById(id)
        .then(res=>{
            setJd(res.data)
        })
    },[])
    return (
        <div>
            <NavAdmin></NavAdmin>
            <Row justify="center" align="middle">
            <Card title={jd?.jd?.title || "CREATE NEW JD"} style={{ width: "80%" }}>
                <Input placeholder="Title" value={jd?.jd?.title || ""} onChange={(e) => onChangeInput(e, "title")} style={{marginBottom: "10px"}}/>
                <Input placeholder="Salary" type="number" value={jd?.jd?.salary || ""} onChange={(e) => onChangeInput(e, "salary")} style={{marginBottom: "10px"}}/>
                <Upload accept=".pdf" maxCount={1} {...props} style={{marginBottom: "10px"}}>
                    <Button>Upload your CV</Button>
                </Upload>
                {
                jd && <Col>
                    <iframe 
                    src={`data:application/pdf;base64,${jd?.base_64_jd}`}
                    width="100%" 
                    height="600px"
                    >
                    </iframe>
                </Col>
                } 
                <Button type="primary" onClick={() => createNewJD()} style={{margin:"10px"}}>Create New JD</Button>
            </Card>
            </Row>
        </div>
    )
}