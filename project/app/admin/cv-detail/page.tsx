// @ts-nocheck
"use client";
import { ClientController } from "@/app/controller/ClientController";
import NavAdmin from "@/app/layout/NavAdmin";
import { Button, Card, Input, Upload,Col, Row, message } from "antd";
import { useEffect, useState } from "react";;

export default function CVDetail(prop:any){
    const [cv, setCv] = useState<any>(null)
    const props = {
        beforeUpload: async (file:any) => {
            setPostData({...postData, file: file})
            return false;
        }
    }
    useEffect(()=>{
        const params = new URLSearchParams(window.location.search);
        const id = params.get("id");
        new ClientController().getCVById(id)
        .then(res=>{
            setCv(res.data)
        })
    },[])
    return (
        <div>
            <NavAdmin></NavAdmin>
            <Row justify="center" align="middle">
                <Card title="DETAIL CV" style={{ width: "80%" }}>
                    {/* <div dangerouslySetInnerHTML={{ __html: cv?. }}></div> */}
                    {
                    cv && <Col>
                        <iframe 
                        src={`data:application/pdf;base64,${cv?.base_64_cv}`}
                        width="100%" 
                        height="600px"
                        >
                        </iframe>
                    </Col>
                    } 
                </Card>
            </Row>
        </div>
    )
}