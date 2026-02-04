
import { Button, message, Modal, Row, Upload } from "antd";
import { useEffect, useState } from "react";
import { ClientController } from "../controller/ClientController";
import axios from "axios";

export default function DialogClient(prop:any){
    const [open, setOpen] = useState(false)
    const [file, setFile] = useState(null)
    const props = {
        beforeUpload: async (file:any) => {
            setFile(file)
            return false;
        }
    }
    function sendCV(){
        new ClientController().sendCV({
            idJd: prop.idJd,
            file: file
        }).then(res=>{
            message.success("Send CV successfully")
        }).catch(err=>{
            message.error("Send CV failed")
        })
        closeDialog();
    }
    function closeDialog(){
        setOpen(false)
        prop.closeDialog(false)
    }
    return (
        <div>
            <Modal open={prop.isOpen} onCancel={() => closeDialog()} onOk={() => sendCV()} title="Upload your CV">
                <Row gutter={[16, 16]} justify="center" align="middle">
                    <Upload accept=".pdf" maxCount={1} {...props}>
                        <Button>Upload your CV</Button>
                    </Upload>
                </Row>
            </Modal>
        </div>
    )
}